import sys,re,io
from bs4 import BeautifulSoup
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
src=open(sys.argv[1],encoding='utf-8').read()
for a in sys.argv[2:]:
    i=src.find(a); 
    # find enclosing <tr
    s=src.rfind('<tr',0,i); s=src.rfind('<tr',0,s-1)
    e=src.find('</tr>',i); e=src.find('</tr>',e+5)+5
    h=re.sub(r'<div class="mly-inl".*?</div>','[MLY]',src[s:e],flags=re.S)
    print('=====',a); print(h[:2500]); print()
