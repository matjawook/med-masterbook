"""Set the number of ♥ (rc-h) placed immediately before a phrase.
usage: python -X utf8 hearts_apply.py <html> <spec.py> [--dry]
spec defines HEARTS = [dict(sec=, a=<phrase (exact text, first text node match)>, n=<total hearts>, cell=<optional cell anchor, spaces ignored>), ...]
Phrase must occur in exactly one text node (within `cell` if given) unless nth is given.  Hearts go directly before the phrase;
an existing rc-h span right before it is resized instead of duplicated."""
import sys, re, io
from bs4 import BeautifulSoup, NavigableString
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
path, specf = sys.argv[1], sys.argv[2]; dry = '--dry' in sys.argv
soup = BeautifulSoup(open(path, encoding='utf-8').read(), 'html.parser')
ns = {'SUB': lambda *a: ''}; exec(open(specf, encoding='utf-8').read(), ns); H = ns['HEARTS']
def ct(c): return re.sub(r'\s+', '', c.get_text())
def skip(n): return n.find_parent(['script', 'style']) or n.find_parent(class_=re.compile('quiz|qo|exam-ana'))
def mk(n): 
    s = soup.new_tag('span'); s['class'] = ['rc-h']; s.string = '♥' * n; return s
fails = 0
for k, h in enumerate(H):
    root = soup.find(id=h['sec']); a = h['a']
    cells = [None]
    if h.get('cell'):
        t = h['cell'].replace(' ', '')
        cs = [c for c in root.find_all(['td', 'th']) if t in ct(c) and not c.find_parent(class_=re.compile('quiz|qo|exam-ana')) and not any(t in ct(y) for y in c.find_all(['td', 'th']))]
        if len(cs) != 1: print(f'FAIL#{k} cell x{len(cs)}: {h["cell"]}'); fails += 1; continue
        scope = cs[0]
    else: scope = root
    nodes = [x for x in scope.find_all(string=lambda s: a in s) if not skip(x)]
    if h.get('in') == 'cell':    # cell whose own text starts with the phrase (hearts/spaces ignored)
        st = lambda x: next((ct(p).lstrip('♥') for p in x.parents if p.name in ('td', 'th')), '')
        nodes = [x for x in nodes if st(x).startswith(a.replace(' ', ''))][:1]
    elif h.get('in') == 'p': nodes = [x for x in nodes if not x.find_parent('table')]
    if 'nth' in h: nodes = [nodes[h['nth']]] if len(nodes) > h['nth'] else []
    if '--ctx' in sys.argv and (len(nodes) != 1 or 'nth' in h): print('   ', a, [ct(n.find_parent(['td','th','p','h3','div']))[:70] for n in nodes])
    if len(nodes) != 1: print(f'FAIL#{k} phrase x{len(nodes)}: {a}  [{h["sec"]}]'); fails += 1; continue
    node = nodes[0]; s = str(node); i = s.index(a)
    pre = s[:i]
    # existing hearts directly before?
    prev = None
    if pre.strip() == '':
        cur = node
        while cur is not None and cur.previous_sibling is None and cur.parent is not root and cur.parent.name in ('strong', 'b', 'em', 'span'):
            cur = cur.parent
        p = cur.previous_sibling
        if p is not None and getattr(p, 'name', None) == 'span' and 'rc-h' in (p.get('class') or []): prev = p
    elif re.search(r'♥+$', pre):
        m = re.search(r'♥+$', pre); pre = pre[:m.start()]
    if prev is not None:
        if len(prev.get_text()) >= h['n']: print(f'note#{k} already {len(prev.get_text())}>= {h["n"]}: {a}')
        prev.string = '♥' * h['n']
    else:
        sp = mk(h['n'])
        if pre.strip() == '' and pre == '':
            node.insert_before(sp)
        else:
            node.insert_before(NavigableString(pre)); node.insert_before(sp)
            node.replace_with(NavigableString(s[i:])) if False else None
            node.extract(); sp.insert_after(NavigableString(s[i:]))
print('hearts', len(H), 'fails', fails)
if fails or dry: print('not written'); sys.exit(0 if dry else 1)
open(path, 'w', encoding='utf-8').write(str(soup)); print('written')
