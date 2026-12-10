# 간계 sec-m1 NADH 하위표에 ④ 간손상 행 추가 (yama p.10 항목 4, ♥)
import re, sys
from bs4 import BeautifulSoup
p = sys.argv[1]
s = BeautifulSoup(open(p, encoding='utf-8').read(), 'html.parser')
t = s.find(id='sec-m1').find(string=re.compile('1일 약 160g 이상 섭취 시 ADH'))
tb = t.find_parent('tbody')
assert '④ 간손상' not in tb.get_text()
tb.append(BeautifulSoup('<tr><th class="sub-k">④ 간손상</th><td class="sub-v"><span class="rc-h">♥</span>대사과정에서 생긴 <strong>활성산소</strong>가 간 손상을 유발</td></tr>', 'html.parser'))
open(p, 'w', encoding='utf-8').write(str(s)); print('nadh ok')
