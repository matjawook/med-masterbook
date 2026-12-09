import sys, re, io, copy
from bs4 import BeautifulSoup
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
soup = BeautifulSoup(open(sys.argv[1], encoding='utf-8').read(), 'html.parser')
for d in soup.select('div.rc-add, div.mly-inl'): d.decompose()
pats = sys.argv[2:]
secs = None
for tr in soup.find_all('tr'):
    if tr.find_parent("tr") or tr.find(class_="qo") or (tr.find_parent("table") and tr.find_parent("table").find(class_="qo")): continue
    t = re.sub(r'\s+', ' ', tr.get_text(' | ', strip=True))
    for p in pats:
        if re.search(p, t):
            sec = tr.find_parent('section')
            print(f"[{sec.get('id') if sec else '?'}] {t[:500]}")
            break
