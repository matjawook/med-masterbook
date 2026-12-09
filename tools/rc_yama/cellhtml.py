import sys, re, io
from bs4 import BeautifulSoup
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
soup = BeautifulSoup(open(sys.argv[1], encoding='utf-8').read(), 'html.parser')
def norm(s): return re.sub(r'\s+', ' ', s).strip()
def ctext(c):
    parts = []
    for d in c.descendants:
        if isinstance(d, str):
            if any((p.get('class') and 'mly-inl' in p.get('class')) for p in d.parents if getattr(p, 'get', None) and p is not c):
                continue
            parts.append(d)
    return norm(' '.join(parts)).replace(' ', '')
for a in sys.argv[2:]:
    a2 = a.replace(' ', '')
    cands = [c for c in soup.find_all(['td', 'th']) if a2 in ctext(c)]
    cands = [c for c in cands if not any(a2 in ctext(x) for x in c.find_all(['td', 'th']))]
    print(f'=== {a} x{len(cands)}')
    for c in cands:
        sec = c.find_parent('section')
        tbl = c.find_parent('table')
        while tbl and 'sub-tbl' in (tbl.get('class') or []):
            tbl = tbl.find_parent('table')
        th = [norm(x.get_text()) for x in tbl.select('thead th')] if tbl else []
        tr = c.find_parent('tr')
        while tr.find_parent('tr') and 'sub-tbl' in (tr.find_parent('table').get('class') or []):
            tr = tr.find_parent('tr')
        cells = tr.find_all(['td', 'th'], recursive=False)
        idx = cells.index(c) if c in cells else -1
        print(f'[{sec.get("id") if sec else "?"}] tbl={tbl.get("class") if tbl else None} thead={th} col={idx}/{len(cells)} cls={c.get("class")}')
        print('ROWHEAD:', norm(cells[0].get_text())[:80])
        h = ''.join(str(x) for x in c.contents)
        h = re.sub(r'<div class="mly-inl".*?</div>', '[MLY]', h, flags=re.S)
        print(h[:3000])
        print()
