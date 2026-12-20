"""Look up Mouser stock and prices (read-only search API; never orders anything).

  python3 tools/mouser.py pn 594-5083NW220K0J 282838-6     # by part number
  python3 tools/mouser.py kw "220K 2W metal film axial"     # by keyword

Needs a Mouser Search API key in MOUSER_SEARCH_KEY, or in ~/.config/mouser.env as
MOUSER_SEARCH_KEY=... . The key is never printed.
"""
import json
import os
import sys
import time
import urllib.request


def key():
    if os.environ.get('MOUSER_SEARCH_KEY'):
        return os.environ['MOUSER_SEARCH_KEY']
    p = os.path.expanduser('~/.config/mouser.env')
    for l in open(p):
        l = l.strip().removeprefix('export ')
        if l.startswith('MOUSER_SEARCH_KEY='):
            return l.split('=', 1)[1].strip('"\'')
    raise SystemExit('no MOUSER_SEARCH_KEY')


def call(kind, body):
    r = urllib.request.Request(f'https://api.mouser.com/api/v1/search/{kind}?apiKey={key()}',
                               json.dumps(body).encode(), {'Content-Type': 'application/json'})
    d = json.load(urllib.request.urlopen(r, timeout=30))
    if d.get('Errors'):
        raise SystemExit(d['Errors'])
    return (d.get('SearchResults') or {}).get('Parts', [])


mode, *qs = sys.argv[1:]
for q in qs:
    print('##', q)
    parts = call('partnumber', {'SearchByPartRequest': {'mouserPartNumber': q}})[:3] if mode == 'pn' else \
        call('keyword', {'SearchByKeywordRequest': {'keyword': q, 'records': 25, 'startingRecord': 0}})
    for p in parts:
        price = (p.get('PriceBreaks') or [{}])[0].get('Price')
        print(' | '.join(str(x) for x in (p['MouserPartNumber'], p['ManufacturerPartNumber'], p['Manufacturer'],
                                          p['Description'][:70], f"stock {p.get('AvailabilityInStock')}", price,
                                          p.get('LifecycleStatus') or '', p.get('LeadTime') or '')))
    time.sleep(.7)
