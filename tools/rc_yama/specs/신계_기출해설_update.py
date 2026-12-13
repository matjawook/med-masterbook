"""신계 기출해설(답지, 9-14주차) 반영: 해설 보강 + 본문 ♥ + 19학번 지문 미확보 문항의 답지 포인트 표."""
import re
F = '신계내과학_기말핵심_기출마스터북.html'
h = open(F, encoding='utf8', newline='').read()
H = '<span class="rc-h">♥</span>'

def sub(old, new):
    global h
    assert h.count(old) == 1, (h.count(old), old[:80])
    h = h.replace(old, new)

# 1) 본문
sub('위벽속폐(痿躄屬肺) … 총인폐수화열(總因肺受火熱)', f'위벽속폐(痿躄屬肺) … {H}총인폐수화열(總因肺受火熱)')
sub('골위 = 폐겸신병(肺兼腎病)(의종금감(醫宗金鑑)) →', f'골위 = {H}폐겸신병(肺兼腎病)(의종금감(醫宗金鑑), 兼(겸)을 乘(승)으로 바꾸면 틀림) →')
sub('근막건(筋膜乾) → 근급이련(筋急而攣)</td>', f'근막건(筋膜乾) → 근급이련(筋急而攣)<br/>{H}思想無窮 所願不得 意淫於外 入房太甚 宗筋弛縱 發爲筋痿 及爲白淫(사상무궁 소원부득 의음어외 입방태심 종근이종 발위근위 급위백음)</td>')
sub('<span class="rc-h">♥</span>≥ 6.5%</strong></td></tr>', '<span class="rc-h">♥</span>≥ 6.5%</strong></td></tr><tr><td><strong>확진 조건</strong></td><td colspan="3">HbA1c를 뺀 항목 중 1개 이상이 서로 다른 날 2회 이상 나타나야 한다</td></tr>')
sub('1기 후 5년 — 미세알부민뇨(+) · 일반뇨검사(-)', '1기 후 5년 — 미세알부민뇨(+) · 일반뇨검사(-)<br/>정상 10~20mg/day 이하 · 거대알부민뇨 300mg/day 이상 · 아침 배뇨 기준은 20~200μg/min(교과서)')
sub('점액수종(비함요 부종) · 변비 · 피로', '점액수종(비함요 부종, 저하증을 방치하면 발전) · 변비 · 피로')
sub('<td class="sub-v">LDL 비슷 · TG↑ · HDL↓</td>', '<td class="sub-v">LDL은 정상인과 비슷 · TG↑ · HDL↓</td>')
sub('급격한 혈당 상승으로 발견</td>', f'급격한 혈당 상승으로 발견 · {H}공복 시 고혈당과 당부하 시 과도 상승은 2형과 공통(기전은 다름)</td>')
sub('고혈압 지속성 60%/발작성 40% ·', f'고혈압 지속성 60%/발작성 40%({H}증상이 갑자기 왔다 사라지는 발작이며 간질 발작이 아님) ·')
sub('ACTH 비의존성 15%</strong></th>', 'ACTH 비의존성 15%</strong>(내인성 기준)</th>')

# 2) 기출분석 카드
sub('신경병증 최다는 <strong>다발성 말초</strong>(2회)', '신경병증 최다는 <strong>다발성 말초</strong>(3회)')
sub('"肝心火(간심화)"는 틀린 원문이다.', '"肝心火(간심화)"는 틀린 원문이다.<br/>19학번 기말도 글자를 바꿔 냈다: 腎家(신가) → <strong>胃家(위가)</strong>, 痿躄屬肝(위벽속간) → <strong>痿躄屬肺(위벽속폐)</strong>, 肺乘腎病(폐승신병) → <strong>肺兼腎病(폐겸신병)</strong>.')
sub('폐경 후는 <strong>소주골</strong> 감소.</td>', '폐경 후는 <strong>소주골</strong> 감소.<br/>크롬친화세포종의 발작은 간질 발작이 아니다. 내당능장애는 2시간 혈당 <strong>140~199</strong>. 당뇨 지질이상은 LDL이 아니라 <strong>TG↑·HDL↓</strong>.</td>')

# 3) 해설
def ox(q, add):
    global h
    i = h.index(f'id="fb-{q}"'); k = h.index('<strong>해설</strong></td><td>', i); e = h.index('</td>', k + 30)
    assert e - i < 1500
    h = h[:e] + ('<br/>↳ ' + add) + h[e:]

def opt(q, n, new=None, add=None):
    global h
    i = h.index(f'id="fb-{q}"'); k = h.index(f'<td class="qo"><strong>{n}</strong>', i)
    e = h.index('</td></tr>', k); s = h.rindex('<td>', k, e) + 4
    assert e - i < 6000
    h = h[:s] + (new if new else h[s:e] + '<br/>↳ ' + add) + h[e:]

ox('p19_5', '수업자료 기준 단위는 mOsm/kg이다. 묽은 체액에서는 mOsm/L와 값이 거의 같아 섞어 쓴다.')
ox('p20_4', '그래서 양측 부신절제술은 현재 거의 하지 않는다.')
ox('p20_14', '공복 시 고혈당과 당부하 시 혈당 급상승은 <strong>1형·2형 공통</strong>이며 기전만 다르다.')
ox('p21_39', '이 비율은 <strong>내인성</strong> 쿠싱증후군 기준이다. 외인성까지 넣으면 맞지 않으므로 지문에 "내인성"이 있는지 확인한다.')
ox('p21_21', '교과서 394쪽 문장에서 중성지방을 콜레스테롤로 바꿔 낸 문제다.')
ox('p21_24', '교과서 404쪽 문장의 주어를 바꿔 낸 문제다.')
opt('p19_35', '②', add='보기의 원래 명칭은 산발성 <strong>무통성</strong> 갑상선염이며 "무통성"이 빠진 것으로 보인다.')
opt('p20_34', '①', add='혈액 삼투압이 높아져 물을 많이 마신다. 시험지에는 "부갑상샘저하증"으로 적혀 있었으나 항진증이라야 답이 성립한다.')
opt('p20_37', '③', add='HbA1c를 뺀 항목 중 1개 이상이 서로 다른 날 2회 이상 나타나야 확진한다.')
opt('p20_38', '④', add='혈장 삼투압은 정상 범위인데 소변 삼투압만 크게 낮은 것이 핵심이다.')
opt('p21_4', '②', new='十全流氣飮(십전류기음)은 <strong>痰氣交阻(담기교조)</strong>형 영류 처방이다.<br/>↳ 스트레스, 이노, 흉민이 있을 때 疏肝解鬱(소간해울)·理氣化痰(이기화담)한다.')
opt('p21_4', '④', add='익기양영탕·시호청간산·자음강화탕은 수업에서 다루지 않았다. 허증이므로 보익 처방을 고르면 된다.')
opt('p21_5', '①', new='煖肝煎(난간전)은 <strong>肝腎陰寒(간신음한)</strong> 처방이다.<br/>↳ 小腹冷痛(소복냉통), 寒疝(한산)에 쓴다.')
opt('p21_5', '②', new='桃紅四物湯(도홍사물탕)은 <strong>血虛血瘀(혈허혈어)</strong> 처방이다.')
opt('p21_5', '③', add='신양허라면 畏寒肢冷(외한지랭), 舌淡(설담), 脈沈遲(맥침지)가 보여야 한다.')
opt('p21_5', '④', add='咳嗽(해수), 咯血(각혈), 咽燥(인조)처럼 폐음허로 볼 증상이 없다.')
opt('p21_5', '⑤', add='골다공증 한방 처방은 수업자료와 교과서에 없으므로 변증으로 푼다.')
opt('p21_6', '④', add='정상 수치: TSH 0.4~4, Free T4 0.8~1.8, Anti-Tg Ab 100 미만, TPO Ab 35~60, TSHR Ab 1.5~1.75 미만.')
opt('p21_3', '③', add='물을 제한해도 희석뇨가 계속 나오면 요붕증, 소변이 농축되면 원발성 번갈다음증이다.')
opt('p21_18', '④', add='수업에서는 다루지 않았고 교과서에 나오는 내용이다.')

# 4) 19학번 지문 미확보 문항
rows = [
 ('중간 9번', '미세알부민뇨는 <strong>30~300mg/day</strong>이다. 아침 배뇨 기준은 20~200mg이 아니라 <strong>20~200μg/min</strong>이 정확하다(답지 판정은 O).', 's5-dm-sogal', '5-1. 신증'),
 ('중간 12번', '점액수종은 쿠싱증후군이 아니라 <strong>갑상선 질환</strong>(기능항진증·기능저하증)에서 생긴다.', 's3-hyper-hypo', '3-1'),
 ('기말 19번', '크롬친화세포종은 발작성 증상과 고혈압을 일으키지만 <strong>간질 발작이 아니다</strong>(답지 판정은 X, 애매하다고 표시).', 's5-adrenal-meta', '5-2. 크롬친화세포종'),
 ('기말 43번 ④', '腎家(신가)가 아니라 <strong>胃家(위가)</strong>이다. 틀린 선지로 이 문항의 답이다.', 's4-para-bone', '4-2. 골위'),
 ('기말 44번 ③', '思想無窮 所願不得(사상무궁 소원부득) …으로 시작하는 <strong>筋痿(근위)</strong> 원문이다. 맞는 선지이다.', 's4-para-bone', '4-2. 골위'),
 ('기말 46번 ①', '당뇨병의 LDL은 정상인과 비슷하고 <strong>TG는 증가, HDL은 감소</strong>한다. 틀린 선지로 이 문항의 답이다.', 's5-dm-sogal', '5-1. 당뇨 지질이상'),
 ('기말 47번 ①', '其症皆隸五臟 其原皆由肝火(기증개례오장 기원개유간화). 맞는 선지이다.', 's4-hashi-cancer', '4-1. 영류'),
 ('기말 49번 ④', '원문은 <strong>肺兼腎病(폐겸신병)</strong>이다. 복기본에는 肺乘腎病(폐승신병)으로 적혀 있다.', 's4-para-bone', '4-2. 골위'),
 ('기말 50번 ④', '당뇨병성 신경병증의 최다 형태는 <strong>다발성 말초신경병증</strong>이며 양측 하지 감각장애로 나타난다. 이 문항의 답이다.', 's5-dm-sogal', '5-1. 신경병증'),
 ('기말 52번 ①', '내당능장애는 2시간 혈당 <strong>140~199mg/dL</strong>이다. 맞는 선지이다.', 's5-dm-sogal', '5-1. 진단기준'),
 ('기말 52번 ③', '肝(간)이 아니라 <strong>痿躄屬肺(위벽속폐), 總因肺受火熱(총인폐수화열)</strong>이다. 틀린 선지로 이 문항의 답이다.', 's4-para-bone', '4-2. 골위'),
]
ids = set(re.findall(r'id="([\w-]+)"', h))
FIX = {}
for r in rows:
    if r[2] not in ids: FIX[r[2]] = [x for x in ids if x[:2] == r[2][:2] and 'ana' not in x]
assert not FIX, FIX
body = ''.join(f'<tr><td class="kc">{a}</td><td>{b}</td><td><a href="#{c}">{d} ↗</a></td></tr>' for a, b, c, d in rows)
card = ('<div class="card" data-source="ex" id="subquiz-shin-19k">\n<div class="card-header">\n'
 '<div class="card-title">📝 신계 19학번 · 시험지 원문이 없는 문항의 답지 포인트</div>\n'
 '<div class="card-badges"><span class="badge-scope badge-exam">19학번 중간·기말 · 읽기용</span></div>\n</div>\n<div class="card-body">\n'
 '<div class="table-wrap"><table class="tbl"><thead><tr><th style="width:18%;">문항</th><th style="width:60%;">답지로 확인되는 내용</th><th style="width:22%;">본문 위치</th></tr></thead><tbody>'
 + body + '</tbody></table></div>\n</div>\n</div>\n')
sub('<div class="card" data-source="ex" id="subquiz-shin-20">', card + '<div class="card" data-source="ex" id="subquiz-shin-20">')
sub('📝 19학번 실제 기출 (26문항)</a></li>', '📝 19학번 실제 기출 (26문항)</a></li><li><a href="#subquiz-shin-19k" onclick="toggleTocDrawer(false)">📝 19학번 답지 포인트 (원문 없는 문항)</a></li>')

open(F, 'w', encoding='utf8', newline='').write(h)
print('ok', h.count('♥'))
