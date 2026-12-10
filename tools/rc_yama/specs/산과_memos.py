# 산과: 사용자 브라우저 메모(study_markup_ob.json) 13개를 해당 칸에 🐴 한 줄로 반영 (2026-12-11)
import re, io, sys
from bs4 import BeautifulSoup
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
F = '산과_기말핵심_기출마스터북.html'
soup = BeautifulSoup(open(F, encoding='utf-8').read(), 'html.parser')
def ct(c): return re.sub(r'\s+', '', c.get_text())
def deepest(sec, a):
    root = soup.find(id=sec); a = a.replace(' ', '')
    c = [x for x in root.find_all(['td', 'th']) if a in ct(x) and not any(a in ct(y) for y in x.find_all(['td', 'th']))]
    assert len(c) == 1, (sec, a, len(c)); return c[0]
def outer_of(c):
    """deepest cell -> the outer (non-sub-tbl) cell of the same row"""
    while c.find_parent('table', class_='sub-tbl'):
        c = c.find_parent('table', class_='sub-tbl').find_parent(['td', 'th'])
    return c
def add(c, text):
    if c.select_one('.inline-mly') and text in c.get_text(): return
    d = BeautifulSoup('<div class="inline-mly"><span class="mly-tag">🐴</span> ' + text + '</div>', 'html.parser')
    c.append(d)
M = [
 ('sec-w9',  '奪命散合生化湯(탈명산합생화탕)', False, '옆구리 답답 &gt; 탈재명'),
 ('sec-w9',  '理氣活血(이기활혈)行滯催生', False, '흩음 혈어'),
 ('sec-w9',  '임신중절제술은뚜렷한육경가진유경성근종에한함', True, '정유경만 임신중 절제 가능'),
 ('sec-w9',  '獨蔘湯(독삼탕)催生如意散(최생여의산)', False, '기허 힘없음 여의산은 독하다'),
 ('sec-w9',  '산과적진결합선<10cm', True, '입구 10 · 12 · 11.5 / 중간 10.5 · 11.5 · 13.5 / 제왕절개 9 : 왕구 / 바깥 8'),
 ('sec-w9',  '부종·염증성병변·뾰족콘딜로마', True, '외음부 부종 / 질 같은 너 / 목 유착 / 자궁 후굴'),
 ('sec-w10', '만기출혈최다원인', False, '태반 잔류, 혈종, 왕자궁, 왕양수, 고혈압, 감염, 복구 잘 안됨 / 찌꺼기 높고 큰 느낌?'),
 ('sec-w10', '적혈구·탈락막·상피세포·박테리아', False, '성분 : 젖딸상박'),
 ('sec-w10', '병적산후복통', True, '병적 4일 열X 오로O 단단 정상'),
 ('sec-w12', '麻黃(마황)·白芍藥(백작약)·人蔘(인삼)·甘草(감초)', False, '유즙 나오는 백인이 마약을 감춰'),
 ('sec-w13', '굴신불편·통증부위이동(유주성)·찌르는극렬통', False, '외감형 유주성 : 밖에 싸돌아다니는 오지는 기생'),
 ('sec-w13', '百合固金湯(백합고금탕)', False, '어머 대추랑 백합이랑 청자'),
 ('sec-w13', '下乳通泉散(하유통천산)', False, '유즙 진한 통천이 쏴요 쌩큐'),
]
for sec, a, outer, text in M:
    c = deepest(sec, a)
    if outer:
        tr = c.find_parent('tr')
        while tr.find_parent('table', class_='sub-tbl'): tr = tr.find_parent('table', class_='sub-tbl').find_parent('tr')
        c = tr.find_all(['td', 'th'], recursive=False)[-1] if a != '병적산후복통' else tr.find_all(['td', 'th'], recursive=False)[-1]
    add(c, text)
    print('ok', sec, a[:20], '->', c.name, (c.get('class') or ''))
open(F, 'w', encoding='utf-8').write(str(soup))
