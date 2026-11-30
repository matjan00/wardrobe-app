"""Refresh docs/data/finds.json from live Vinted listings (run by .github/workflows/vinted-watch.yml).

For every watch in tools/watch.json: search vinted.pl, keep listings in the wanted sizes and price,
replace that idea's finds with the cheapest ones, and write new_finds.md for listings that are new
and at or under the notify price (the workflow turns that file into a GitHub issue = an email)."""
import json, os, re, sys, time, urllib.error, urllib.parse, urllib.request, http.cookiejar

ROOT = os.path.join(os.path.dirname(__file__), '..')
FINDS = os.path.join(ROOT, 'docs', 'data', 'finds.json')
SEEN = os.path.join(ROOT, 'tools', 'watch_seen.json')
BASE = 'https://www.vinted.pl'
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'
# rough PLN rates for listings priced in other currencies
RATES = {'PLN': 1, 'EUR': 4.25, 'SEK': 0.39, 'DKK': 0.57, 'CZK': 0.17, 'HUF': 0.011, 'GBP': 4.95, 'RON': 0.85}
BAD = ('satisfactory', 'zadowalaj', 'dostateczn')

jar = http.cookiejar.CookieJar()
opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))

def get(url, js=False):
    req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': 'application/json, text/plain, */*' if js else 'text/html',
                                               'Accept-Language': 'pl-PL,pl;q=0.9,en;q=0.8'})
    with opener.open(req, timeout=30) as r:
        return r.read().decode('utf-8', 'replace')

def pln(p):
    if isinstance(p, dict):
        return round(float(p.get('amount', 0)) * RATES.get(p.get('currency_code', 'PLN'), 1), 2)
    return float(p or 0)

def search(q, max_price):
    qs = urllib.parse.urlencode({'search_text': q, 'order': 'newest_first', 'per_page': 96, 'page': 1})
    last = None
    for path in ('/api/v2/catalog/items', '/web/api/core/catalog/items'):
        try:
            data = json.loads(get(f'{BASE}{path}?{qs}', js=True))
            return data.get('items', [])
        except urllib.error.HTTPError as e:
            print(f'{path}: HTTP {e.code}')
            last = e
    raise last

def norm(s):
    return re.sub(r'\s+', ' ', str(s or '')).strip().lower()

def main():
    cfg = json.load(open(os.path.join(ROOT, 'tools', 'watch.json')))
    try:
        get(BASE + '/')  # sets the anonymous session cookie the API needs
    except urllib.error.HTTPError as e:
        print('home page: HTTP', e.code)
    print('cookies:', [c.name for c in jar])
    finds = json.load(open(FINDS))
    seen = json.load(open(SEEN)) if os.path.exists(SEEN) else {}
    new_lines = []
    for w in cfg['watches']:
        got = {}
        for q in w['queries']:
            for it in search(q, w['max_price']):
                brand = norm(it.get('brand_title'))
                size = norm(it.get('size_title'))
                price = pln(it.get('price'))
                cond = norm(it.get('status'))
                if w['brand_contains'] not in brand: continue
                if not any(re.search(r'(^|\D)' + re.escape(s) + r'(\D|$)', size) for s in w['sizes']): continue
                if not price or price > w['max_price'] or any(b in cond for b in BAD): continue
                photo = (it.get('photo') or {}).get('url', '')
                url = it.get('url') or f"{BASE}/items/{it['id']}"
                got[it['id']] = dict(idea=w['idea'], title=it.get('title', ''), brand=it.get('brand_title', ''),
                                     size=it.get('size_title', ''), price=price, condition=it.get('status', ''), url=url, photo=photo)
            time.sleep(2)
        fresh = sorted(got.values(), key=lambda f: f['price'])[: w['keep']]
        if not got:
            print(f"{w['idea']}: no listings returned, keeping the old finds")
            continue
        old_ids = set(seen.get(w['idea'], []))
        for i, f in got.items():
            if str(i) not in old_ids and f['price'] <= w['notify_under']:
                new_lines.append(f"- [{f['title']}]({f['url']}): **{f['price']:.0f} zł**, rozmiar {f['size']}, {f['condition']}")
        seen[w['idea']] = sorted(set(old_ids) | {str(i) for i in got})
        finds['finds'] = [f for f in finds['finds'] if f['idea'] != w['idea']] + fresh
        print(f"{w['idea']}: {len(got)} matching, kept {len(fresh)}")
    finds['updated'] = time.strftime('%Y-%m-%d')
    json.dump(finds, open(FINDS, 'w'), ensure_ascii=False, indent=1)
    json.dump(seen, open(SEEN, 'w'), indent=1)
    if new_lines:
        open(os.path.join(ROOT, 'new_finds.md'), 'w').write(
            'Nowe oferty na Vinted w Twoim rozmiarze, w cenie do progu z listy życzeń:\n\n' + '\n'.join(new_lines) +
            '\n\nZnajdziesz je też w aplikacji: Ideas → Wishlist (po aktualizacji).\n')

if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        print('Vinted search failed:', e)
        sys.exit(1)
