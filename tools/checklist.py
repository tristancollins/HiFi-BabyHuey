"""Make the build checklist, docs/build-checklist.md and .pdf.

  python3 tools/checklist.py

The steps, heights and notes are below; heights come from docs/digikey-heights.csv (tools/heights.py) and datasheets.
Quantities are counted from the refs. Stops if a part on the board is missing, listed twice, or has another value.
The PDF needs headless Chrome (npx playwright install chromium).
"""
import glob
import html
import os
import re
import subprocess
import tempfile

# (title, height, note, [(value, refs, board value if different)])
STEPS = [
    ('Zener diodes', '1.9 mm', 'The banded end goes to the square pad.', [
        ('BZX79C10', 'D209 D210 D303 D304 D403 D404')]),
    ('Small resistors', '2.3–2.5 mm', 'R334 and R434 are slim but long: they go in the wider-spaced holes.', [
        ('10R 1%', 'R328 R329 R428 R429', '10r 1%'),
        ('10R 1W flameproof (PR01)', 'R209', '10r 1W'),
        ('10R 2W (G003)', 'R334 R434', '10r 2W'),
        ('100R', 'R317 R318 R319 R320 R417 R418 R419 R420', '100r'),
        ('270R', 'R332 R333 R432 R433', '270r'),
        ('390R', 'R321 R322 R421 R422', '390r'),
        ('470R', 'R304 R404', '470r'),
        ('1k', 'R206 R207 R306 R307 R310 R311 R326 R327 R406 R407 R410 R411 R426 R427'),
        ('22k', 'R201 R203 R314 R414'),
        ('47k', 'R211 R305 R405'),
        ('100k', 'R303 R403'),
        ('220k', 'R315 R316 R415 R416'),
        ('330k', 'R205 R212'),
        ('1M high-voltage (HVR25)', 'R202 R204 R312 R313 R335 R336 R412 R413 R435 R436', '1Meg')]),
    ('UF4007 diodes', '2.7 mm', 'The banded end goes to the square pad. They do not all face the same way.', [
        ('UF4007', 'D201 D202 D203 D204 D205 D206 D207 D208')]),
    ('Larger resistors', '3.5–4 mm', 'R210 is the high-voltage 330k (HVR37), not one of the small 330k. '
     'R208 looks like these but stands off the board: keep it for step 11.', [
        ('1k 2W', 'R330 R331 R430 R431'),
        ('22k 2W', 'R323 R423'),
        ('47k 2W', 'R324 R325 R424 R425'),
        ('220k 2W', 'R308 R309 R408 R409'),
        ('330k high-voltage (HVR37)', 'R210', '330k')]),
    ('Ground loop breaker diodes', '5.3 mm', 'The banded end goes to the square pad.', [
        ('SB550A (SF51-B on the board)', 'D101 D102 D103 D104', 'SF51-B')]),
    ('LEDs', '5.6 mm', 'These must be red. The long lead (anode) goes to the round pad, marked +.', [
        ('Red 3 mm', 'D301 D302 D401 D402', 'Red')]),
    ('Test points', '5.6 mm', '', [
        ('Black (Keystone 5006)', 'TP301 TP302 TP303 TP304 TP305 TP401 TP402 TP403 TP404 TP405', 'TestPoint')]),
    ('Trimmers', '6.4 mm', 'Check the code on each one: 501, 102 or 503. RV301 and RV401 are fitted **instead of** '
     'R302 and R402. Before power-up, set them to 680R, measured across the empty R302 and R402 holes.', [
        ('500R (code 501; 470r on the board)', 'RV201 RV302 RV402', '470r'),
        ('1k (code 102)', 'RV301 RV401', '1k'),
        ('50k (code 503)', 'RV202 RV303 RV304 RV403 RV404', '50k')]),
    ('Ground loop breaker resistor', '7.9 mm', '', [('10R 5W', 'R101', '10r 5W')]),
    ('Small transistors', 'about 8–9 mm\\*', 'Match the shape to the printed outline: some are turned 180°. On the '
     '2N5551s, bend the middle leg back slightly, towards the rounded side, and look for solder bridges between emitter '
     'and base. On the STU9HN65M2s, the metal tab is live.', [
        ('2N5551BU', 'Q301 Q302 Q303 Q304 Q306 Q307 Q401 Q402 Q403 Q404 Q406 Q407', '2n5551'),
        ('STU9HN65M2', 'Q305 Q308 Q405 Q408')]),
    ('Hot resistor, stood off the board', 'about 9 mm\\*', 'Stand it at least 5 mm off the board, clear of C205.', [
        ('22R 2W flameproof', 'R208', '22r 2W')]),
    ('Terminal blocks', '10–11.3 mm\\*', 'Wire entry faces the board edge.', [
        ('6-way', 'J112 J113', 'Screw_Terminal_01x06'),
        ('2-way', 'J101 J102 J103 J104 J105 J106 J108 J109 J110 J111', 'Screw_Terminal_01x02')]),
    ('Small electrolytics', '12.5–13.5 mm', 'The long lead (+) goes to the square pad.', [
        ('47µ 25V', 'C207 C306 C406', '47u 25V'),
        ('10µ 200V', 'C212', '10u 200V')]),
    ('Inrush thermistor', 'about 14 mm\\*', 'It runs hot. Keep the disc off the board and clear of its neighbours.', [
        ('CL-140', 'TH201', 'CL140')]),
    ('Film capacitors', '16.5–17.6 mm', '', [
        ('220n 630V', 'C302 C303 C402 C403'),
        ('150n X2', 'C101', '150n X class')]),
    ('Medium electrolytics', '17.5–20 mm', 'The long lead (+) goes to the square pad. **On all seven, '
     'that is ground.**', [
        ('10µ 160V', 'C209', '10u 160V'),
        ('47µ 160V', 'C206 C211 C304 C305 C404 C405', '47u 160V')]),
    ('Valve sockets', 'other side of the board', 'Fit these from the back (solder side) and solder them on the component '
     'side, before the tall capacitors get in the way: C203 and C204 are close to U402. Line up the key or gap with the '
     'printed outline, and check each socket sits square. They are not in the Digikey order.', [
        ('9-pin, for ECC83', 'U301 U401', 'ECC83'),
        ('Octal, for EL34', 'U302 U303 U402 U403', 'EL34')]),
    ('Tall electrolytics', '26.5–27 mm', 'The long lead (+) goes to the square pad. **On C202 that is ground.**', [
        ('2200µ 25V', 'C203 C204', '2200u 25V'),
        ('470µ 100V', 'C201 C202', '470u 100V'),
        ('47µ 500V', 'C205 C210 C307 C407', '47u 500V'),
        ('10µ 450V', 'C208', '10u 450V')]),
    ('Q202 and its heatsink', '25 mm', 'Screw Q202 to the heatsink first, using the **upper (18.3 mm)** hole, then fit '
     'both to the board and solder last. Legs stay straight.', [
        ('Heatsink, 25 mm (HSE-B20254-035H)', 'HS202', 'HSE-B20250-040H'),
        ('FQPF7P20', 'Q202')]),
    ('Q201 and its heatsink', '38 mm', 'The 38 mm heatsink needs 41 mm or more from the board to the bottom panel. If '
     'there is less, use the spare 25 mm one, with its 18.3 mm hole. Bend the middle leg 2.54 mm forward, '
     'away from the heatsink, starting below its wide part. Screw Q201 on using the **19.9 mm** hole, try it in the '
     'board, then solder last. [Details](bom-review.md#fitting-q201-use-the-upper-screw-hole).', [
        ('Heatsink, 38 mm (HSE-B20380-040H)', 'HS201', 'HSE-B20250-040H'),
        ('FCPF11N60F', 'Q201')]),
]
EMPTY = 'C301 C401 R301 R401 R302 R402 R213'.split()
WIRE = 'J107'  # solder pad for the earth wire

CHECKS = [
    'Every electrolytic has its + lead in the square pad. **C202, C206, C209, C211, C304, C305, C404 and C405 have + to '
    'ground**, because they are on negative supplies',
    'Every diode has its band at the square pad, and D301, D302, D401 and D402 have their long lead at +',
    'Both MOSFETs on heatsinks are screwed down, and nothing metal touches the ground copper near them',
    'RV301 and RV401 are set to 680R',
    'RV303, RV304, RV403 and RV404 are fully counter-clockwise',
    'Every joint is soldered, with no bridges, and lead offcuts are cleared away',
    'The HT fuse F101 (T500mA, off the board) is in series with one 275 V wire to J101, and sleeved',
    'The mains earth goes straight from the inlet to a chassis bolt',
]


def board():
    text, parts = open('BabyHuey.kicad_pcb').read(), {}
    for b in re.split(r'\n\t(?=\(footprint )', text)[1:]:
        prop = lambda n: re.search(rf'\(property "{n}" "([^"]*)"', b)[1]
        if not prop('Reference').startswith('MH'):
            parts[prop('Reference')] = prop('Value')
    return parts


def check():
    parts, seen = board(), []
    for _, _, _, rows in STEPS:
        for value, refs, *on_board in rows:
            for r in refs.split():
                want = on_board[0] if on_board else value
                if parts.get(r) != want:
                    raise SystemExit(f'{r}: {want} here, {parts.get(r)} on the board')
                seen.append(r)
    listed = seen + EMPTY + [WIRE]
    if len(set(listed)) != len(listed) or set(listed) != set(parts):
        raise SystemExit(f'listed twice, or not on both lists: {set(listed) ^ set(parts)}')
    return len(seen)


def markdown(total):
    out = ['# Build checklist: shortest to tallest', '',
           f'For the rev 3 board ("Dec 2026"), with the parts ordered from Digikey. All {total} fitted parts, in '
           'soldering order, with the heatsinks last. 3xx parts are channel 1 and 4xx are channel 2.', '',
           'Heights are how far each part stands above the board: from Digikey where it lists them '
           '([list](digikey-heights.csv)), otherwise from datasheets. **\\*** means an estimate, so check those against '
           'the real parts.', '',
           '**Leave empty:** C301, C401, R301 and R401 (not used), R302 and R402 (the trimmers RV301 and RV401 replace '
           'them), and R213 (sets the panel LED brightness: choose it when the LED is connected). J107 is a pad for a '
           'soldered wire.', '']
    for n, (title, height, note, rows) in enumerate(STEPS, 1):
        count = sum(len(r[1].split()) for r in rows)
        out += [f'## {n}. {title} ({height}, {count} part{"s" * (count > 1)})', '']
        out += [note, ''] if note else []
        out += ['| Value | Qty | Fitted |', '|---|---|---|']
        out += [f'| {v} | {len(r.split())} | ' + ' '.join(f'☐&nbsp;{x}' for x in r.split()) + ' |' for v, r, *_ in rows]
        out.append('')
    out += ['## Before power-up', ''] + [f'- ☐ {c}' for c in CHECKS]
    out += ['', 'Then follow the [power-up procedure](../README.md#power-up-procedure), which starts with the valves out.', '']
    return '\n'.join(out)


def inline(s):
    s = html.escape(s.replace('\\*', '&#42;'), quote=False).replace('&amp;#42;', '&#42;').replace('&amp;nbsp;', '&nbsp;')
    s = re.sub(r'\[([^]]+)\]\((?:\.\./)?([^)#]+)[^)]*\)', r'\1 (\2)', s)
    s = re.sub(r'☐&nbsp;(\w+)', r'<span class=r><i></i>\1</span>', s)
    return re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)


CSS = '''@page{size:A4;margin:14mm} body{font:10.5pt "Liberation Sans",Arial,sans-serif;margin:0}
h1{font-size:18pt;margin:0 0 8pt} h2{font-size:12pt;margin:0 0 4pt} p{margin:0 0 6pt;line-height:1.35}
section{break-inside:avoid;margin:12pt 0 0} table{border-collapse:collapse;width:100%}
th,td{border:.6pt solid #999;padding:3.5pt 6pt;text-align:left;vertical-align:top} th{background:#eee;font-size:9pt}
td:first-child,th:first-child{width:31%} td:nth-child(2),th:nth-child(2){width:7%}
.r{display:inline-block;width:50pt;line-height:1.5} i{display:inline-block;width:8pt;height:8pt;border:1pt solid #000;
margin-right:3pt;vertical-align:-1pt} li{list-style:none;margin:0 0 5pt;padding-left:15pt;text-indent:-15pt}
li i{margin-right:5pt} ul{padding:0;margin:0}'''


def page(md):
    out = []
    for block in md.strip().split('\n\n'):
        lines = block.split('\n')
        if block.startswith('# '):
            out.append(f'<h1>{inline(block[2:])}</h1>')
        elif block.startswith('## '):
            out.append(f'</section><section><h2>{inline(block[3:])}</h2>')
        elif block.startswith('|'):
            cells = [[inline(c.strip()) for c in l.strip('|').split('|')] for l in lines if not l.startswith('|--')]
            row = lambda c, t: '<tr>' + ''.join(f'<{t}>{x}</{t}>' for x in c) + '</tr>'
            out.append('<table>' + row(cells[0], 'th') + ''.join(row(c, 'td') for c in cells[1:]) + '</table>')
        elif block.startswith('- '):
            out.append('<ul>' + ''.join(f'<li><i></i>{inline(l[4:])}</li>' for l in lines) + '</ul>')
        else:
            out.append(f'<p>{inline(block)}</p>')
    return ('<!DOCTYPE html><html lang=en><meta charset=utf-8><title>Baby Huey build checklist</title>'
            f'<style>{CSS}</style><section>' + '\n'.join(out) + '</section></html>')


md = markdown(check())
open('docs/build-checklist.md', 'w').write(md)
chrome = sorted(glob.glob(os.path.expanduser('~/.cache/ms-playwright/chromium_headless_shell-*/*/*headless*shell')))
if not chrome:
    raise SystemExit('wrote the .md; no headless Chrome for the PDF')
with tempfile.TemporaryDirectory(dir='.') as d:
    open(f'{d}/c.html', 'w').write(page(md))
    # Ubuntu blocks Chrome's sandbox; the only page opened is the one written above
    subprocess.run([chrome[-1], '--headless', '--no-sandbox', '--no-pdf-header-footer', '--print-to-pdf=docs/build-checklist.pdf',
                    'file://' + os.path.abspath(f'{d}/c.html')], check=True, timeout=50, stderr=subprocess.DEVNULL)
print('wrote docs/build-checklist.md and .pdf')
