import sys, re, io, json
from bs4 import BeautifulSoup
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
path, specf = sys.argv[1], sys.argv[2]
dry = '--dry' in sys.argv
src = open(path, encoding='utf-8').read()
soup = BeautifulSoup(src, 'html.parser')
for d in soup.select('div.rc-add'):
    d.decompose()
def SUB(*pairs):
    return '<table class="sub-tbl"><tbody>' + ''.join(f'<tr><th class="sub-k">{k}</th><td class="sub-v">{v}</td></tr>' for k, v in pairs) + '</tbody></table>'
ns = {'SUB': SUB}
exec(open(specf, encoding='utf-8').read(), ns)
EDITS = ns['EDITS']

def norm(s):
    return re.sub(r'\s+', ' ', s).strip()

def ctext(c):
    parts = []
    for d in c.descendants:
        if isinstance(d, str):
            if any((p.get('class') and 'mly-inl' in p.get('class')) for p in d.parents if getattr(p, 'get', None) and p is not c):
                continue
            parts.append(d)
    return norm(' '.join(parts)).replace(' ', '')

HS = re.compile(r'<span class="rc-h">(♥+)</span>')
def unspan(h): return HS.sub(lambda m: m.group(1), h)
def respan(h):
    out = []
    i = 0
    # only outside tags
    for tok in re.split(r'(<[^>]+>)', h):
        if tok.startswith('<'): out.append(tok)
        else: out.append(re.sub(r'♥+', lambda m: '<span class="rc-h">' + m.group(0) + '</span>', tok))
    return ''.join(out)

def find_cell(e):
    root = soup
    if e.get('sec'):
        root = soup.find(id=e['sec'])
    a = e['a'].replace(' ', '')
    cands = [c for c in root.find_all(['td', 'th']) if a in ctext(c)]
    cands = [c for c in cands if not any(a in ctext(x) for x in c.find_all(['td', 'th']))]
    if e.get('exact'):
        cands = [c for c in cands if ctext(c) == a]
    if 'nth' in e:  # pick one when a quiz repeats the same text
        cands = cands[e['nth']:e['nth'] + 1]
    return cands

fails = 0
for k, e in enumerate(EDITS):
    cands = find_cell(e)
    if len(cands) != 1:
        print(f'FAIL#{k} anchor x{len(cands)}: {e["a"]}'); fails += 1; continue
    c = cands[0]
    op = e.get('op', 'rep')
    if op == 'row':
        tr = c.find_parent('tr')
        while tr.find_parent('tr') and tr.find_parent('table') and 'sub-tbl' in (tr.find_parent('table').get('class') or []):
            tr = tr.find_parent('tr')
        new = BeautifulSoup(respan(e['new']), 'html.parser')
        tr.insert_after(new)
        continue
    if op == 'tr':
        tr = c.find_parent('tr')
        while tr.find_parent('tr') and 'sub-tbl' in (tr.find_parent('table').get('class') or []):
            tr = tr.find_parent('tr')
        if tr.select('.mly-inl, .inline-mly'):
            print(f'FAIL#{k} row has mnemonic: {e["a"]}'); fails += 1; continue
        new = BeautifulSoup(respan(e['new']), 'html.parser')
        for x in list(new.contents): tr.insert_before(x)
        tr.decompose()
        continue
    if op == 'sub' and c.select('.inline-mly') and not e.get('mly_ok'):
        print(f'FAIL#{k} cell has inline-mly: {e["a"]}'); fails += 1; continue
    mly = [d for d in c.find_all('div', recursive=False) if 'mly-inl' in (d.get('class') or [])]
    for d in mly: d.extract()
    inner = unspan(''.join(str(x) for x in c.contents))
    if op == 'rep':
        olds = e['old'] if isinstance(e['old'], list) else [e['old']]
        news = e['new'] if isinstance(e['new'], list) else [e['new']]
        ok = True
        for o, n in zip(olds, news):
            if o not in inner:
                print(f'FAIL#{k} old not found: {o!r}\n    IN: {inner[:600]}'); ok = False; fails += 1; break
            inner = inner.replace(o, n, 1)
        if not ok:
            for d in mly: c.append(d)
            continue
    elif op == 'app':
        inner = inner.rstrip() + ' ' + e['new']
    elif op == 'set':
        inner = e['new']
    elif op == 'sub':
        inner = SUB(*e['new'])
        cls = c.get('class') or []
        if 'has-sub-tbl' not in cls: c['class'] = cls + ['has-sub-tbl']
    elif op == 'cut':
        i = inner.find(e['old'])
        if i < 0:
            print(f'FAIL#{k} cut marker not found: {e["old"]!r} IN:  {inner[:600]}'); fails += 1
            for d in mly: c.append(d)
            continue
        inner = re.sub(r'(\s|<br/?>)+$', '', inner[:i])
    if 'class="sub-tbl' in inner:
        cls = c.get('class') or []
        if 'has-sub-tbl' not in cls: c['class'] = cls + ['has-sub-tbl']
    c.clear()
    frag = BeautifulSoup(respan(inner), 'html.parser')
    for x in list(frag.contents): c.append(x)
    for d in mly: c.append(d)

print('edits', len(EDITS), 'fails', fails)
if not dry and fails == 0:
    out = str(soup)
    open(path, 'w', encoding='utf-8').write(out)
    print('written')
