"""Look up the size of every ordered part at DigiKey (read-only), for the build checklist.

  python3 tools/heights.py > docs/digikey-heights.csv

Reads bom/order-digikey.csv. Uses the same keys as digikey.py. A blank height means DigiKey doesn't list one.
"""
import csv
import json
import sys

import digikey

h = digikey.login()
out = csv.writer(sys.stdout, lineterminator='\n')
out.writerow(['DigiKey part number', 'Manufacturer part number', 'Refs', 'Height', 'Size / Dimension',
              'Package / Case', 'Datasheet'])
for r in csv.DictReader(open('bom/order-digikey.csv')):
    pn = r['Digikey part number']
    d = digikey.call('/products/v4/search/keyword', json.dumps({'Keywords': pn, 'Limit': 20, 'Offset': 0}).encode(), h)
    for p in d.get('ExactMatches', []) + d.get('Products', []):
        if any(digikey.norm(v['DigiKeyProductNumber']) == digikey.norm(pn) for v in p['ProductVariations']):
            break
    else:
        print('not found:', pn, file=sys.stderr)
        continue
    a = {x['ParameterText']: x['ValueText'] for x in p.get('Parameters', [])}
    if '-v' in sys.argv:
        print(pn, a, file=sys.stderr)
    # A heatsink's "Fin Height" is its depth: standing on the board, its height is the length
    height = a['Length'] if 'Fin Height' in a else next(
        (v for k, v in a.items() if 'height' in k.lower() and v not in ('-', '')), '')
    size = next((v for k, v in a.items() if 'size / dim' in k.lower() and v not in ('-', '')), '')
    out.writerow([pn, p['ManufacturerProductNumber'], r['Reference'], height, size, a.get('Package / Case', ''),
                  p.get('DatasheetUrl') or ''])
