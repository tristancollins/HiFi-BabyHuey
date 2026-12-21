"""Look up DigiKey UK stock and prices (read-only product search; never orders anything).

  python3 tools/digikey.py pn HSE-B20380-040H-ND 2N5551BU     # DigiKey or manufacturer part number, exact
  python3 tools/digikey.py kw "47uF 160V radial 5.00mm"       # by keyword, in stock only

Needs a DigiKey Production app with Product Information V4: DIGIKEY_CLIENT_ID and DIGIKEY_CLIENT_SECRET,
in the environment or in ~/.config/digikey.env. They are never printed. Marketplace sellers are left out.
Check the maker: a plain number such as 2N5551 matches several.
"""
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

API = 'https://api.digikey.com'


def norm(s):
    return re.sub(r'[^A-Z0-9]', '', (s or '').upper())


def key(name):
    if os.environ.get(name):
        return os.environ[name]
    for l in open(os.path.expanduser('~/.config/digikey.env')):
        l = l.strip().removeprefix('export ')
        if l.startswith(name + '='):
            return l.split('=', 1)[1].strip('"\'')
    raise SystemExit(f'no {name}')


def call(path, data, headers):
    for wait in (3, 6, None):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(API + path, data, headers), timeout=30))
        except urllib.error.HTTPError as e:
            if e.code not in (429, 503) or wait is None:
                raise SystemExit(f'DigiKey: HTTP {e.code} on {path}')
            time.sleep(wait)


def login():
    cid = key('DIGIKEY_CLIENT_ID')
    body = urllib.parse.urlencode({'client_id': cid, 'client_secret': key('DIGIKEY_CLIENT_SECRET'),
                                   'grant_type': 'client_credentials'}).encode()
    t = call('/v1/oauth2/token', body, {'Content-Type': 'application/x-www-form-urlencoded'})
    return {'Authorization': 'Bearer ' + t['access_token'], 'X-DIGIKEY-Client-Id': cid, 'X-DIGIKEY-Locale-Site': 'UK',
            'X-DIGIKEY-Locale-Language': 'en', 'X-DIGIKEY-Locale-Currency': 'GBP', 'Content-Type': 'application/json'}


def search(q, headers, exact=True):
    """Buyable listings (minimum order up to 10) as dicts, one for each kind of packaging."""
    body = {'Keywords': q, 'Limit': 20, 'Offset': 0}
    if not exact:
        body['FilterOptionsRequest'] = {'SearchOptions': ['InStock']}
    d = call('/products/v4/search/keyword', json.dumps(body).encode(), headers)
    out, seen = [], set()
    for p in d.get('ExactMatches', []) + d.get('Products', []):
        for v in p['ProductVariations']:
            pn = v['DigiKeyProductNumber']
            if pn in seen or v.get('MarketPlace') or (v.get('MinimumOrderQuantity') or 1) > 10:
                continue
            if exact and norm(q) not in (norm(pn), norm(p['ManufacturerProductNumber'])):
                continue
            seen.add(pn)
            out.append({'pn': pn, 'mpn': p['ManufacturerProductNumber'], 'maker': p['Manufacturer']['Name'],
                        'text': p['Description']['ProductDescription'],
                        'stock': v.get('QuantityAvailableforPackageType') or 0, 'status': p['ProductStatus']['Status'],
                        'prices': [(b['BreakQuantity'], b['UnitPrice']) for b in v.get('StandardPricing') or []]})
    return out


if __name__ == '__main__':
    mode, *qs = sys.argv[1:]
    h = login()
    with ThreadPoolExecutor(3) as x:
        for q, r in zip(qs, x.map(lambda q: search(q, h, mode == 'pn'), qs)):
            print('##', q, '' if r else '- nothing found')
            for i in r:
                print(' | '.join((i['pn'], i['mpn'], i['maker'], i['text'], f"stock {i['stock']}",
                                  f"£{i['prices'][0][1]}" if i['prices'] else 'no price', i['status'])))
