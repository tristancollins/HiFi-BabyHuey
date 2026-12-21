#!/usr/bin/env bash
# Run ERC and DRC (with schematic parity) in the KiCad 10 container, and compare with a git ref.
#
#   tools/check.sh            # compare the working tree with HEAD
#   tools/check.sh master     # compare with another commit, branch or tag
#
# Prints counts by type for both, then the violations that are new or gone. Needs podman.
# DRC uses the zone fills saved in the board: refill (B) in KiCad before saving if in doubt.
set -euo pipefail
ref=${1:-HEAD}
root=$(git rev-parse --show-toplevel)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
mkdir -p "$tmp/new" "$tmp/old"
cd "$root"
files=$(git ls-files '*.kicad_pcb' '*.kicad_pro' '*.kicad_sch' 'fp-lib-table' 'sym-lib-table' '*.kicad_sym' '*.pretty/*')
for f in $files; do mkdir -p "$tmp/new/$(dirname "$f")"; cp "$f" "$tmp/new/$f"; done
for f in $(git ls-tree -r --name-only "$ref" -- $files); do mkdir -p "$tmp/old/$(dirname "$f")"; git show "$ref:$f" > "$tmp/old/$f"; done
run() {
  podman run --rm --userns=keep-id -e HOME=/tmp -v "$tmp/$1":/o -w /o docker.io/kicad/kicad:10.0 sh -c '
    mkdir -p /tmp/.config/kicad/10.0; cp /usr/share/kicad/template/*-lib-table /tmp/.config/kicad/10.0/
    kicad-cli pcb drc --schematic-parity --severity-all --format json -o drc.json BabyHuey.kicad_pcb >/dev/null 2>&1
    kicad-cli sch erc --severity-all --format json -o erc.json BabyHuey.kicad_sch >/dev/null 2>&1'
}
run new & run old & wait
python3 - "$tmp" "$ref" <<'P'
import collections, json, sys
tmp, ref = sys.argv[1:]
def load(side):
    d = json.load(open(f'{tmp}/{side}/drc.json')); e = json.load(open(f'{tmp}/{side}/erc.json'))
    key = lambda v: (v['type'], tuple(sorted(i['description'] for i in v['items'])))
    return (collections.Counter(key(v) for v in d['violations']), len(d['unconnected_items']),
            collections.Counter(key(v) for s in e['sheets'] for v in s['violations']))
nd, nu, ne = load('new'); od, ou, oe = load('old')
for name, n, o in (('DRC', nd, od), ('ERC', ne, oe)):
    print(f'{name} {ref}: {dict(collections.Counter(k[0] for k in o.elements()))}')
    print(f'{name} now: {dict(collections.Counter(k[0] for k in n.elements()))}')
    for label, x in (('new', n - o), ('gone', o - n)):
        for (t, items), c in x.items():
            print(f'  {label}: {t}: {" / ".join(items)}' + (f' (x{c})' if c > 1 else ''))
print(f'unconnected: {ref} {ou}, now {nu}')
P
