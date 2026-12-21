"""Make the supplier order lists from the main BoM sheet in BabyHuey.xlsx.

  uv run --with openpyxl tools/orders.py

Takes every row of the BabyHuey sheet with "yes" in the Order column, and writes:
  bom/order-mouser.csv, bom/order-digikey.csv   for the suppliers' BoM or basket upload
  the Mouser and Digikey sheets in BabyHuey.xlsx
Edit the main sheet, close it in Excel, then run this. Stops if a part to order has no order number.
"""
import csv

import openpyxl

book = openpyxl.load_workbook('BabyHuey.xlsx')
main = book['BabyHuey']
col = {c.value: c.column - 1 for c in main[6] if c.value}
for sheet, header in (('Mouser', 'MPN-mouser'), ('Digikey', 'Digikey')):
    lines = []
    for r in main.iter_rows(min_row=7, values_only=True):
        if r[col['Order']] != 'yes':
            continue
        refs = r[col['Ref']].strip(' ,')
        if not r[col[header]]:
            raise SystemExit(f'{refs}: no {sheet} order number')
        lines.append((r[col[header]], r[col['Qnty']], refs, r[col['Value']] or ''))
    numbers = [l[0] for l in lines]
    if len(set(numbers)) != len(numbers):
        raise SystemExit(f'{sheet}: the same order number is on two rows')
    with open(f'bom/order-{sheet.lower()}.csv', 'w', newline='') as f:
        csv.writer(f, lineterminator='\n').writerows([(f'{sheet} part number', 'Quantity', 'Reference', 'Value')] + lines)
    s = book[sheet] if sheet in book.sheetnames else book.create_sheet(sheet, book.sheetnames.index('Mouser') + 1)
    s.delete_rows(2, s.max_row)
    s['A1'], s['B1'] = (header if sheet == 'Mouser' else 'Digikey part number'), 'Qty'
    for l in lines:
        s.append(l[:2])
    s.column_dimensions['A'].width = 30
    print(f'{sheet}: {len(lines)} lines, {sum(l[1] for l in lines)} parts')
book.save('BabyHuey.xlsx')
