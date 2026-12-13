"""RC yama (weeks 10-13) conflict fixes and important new points for 재활의학.
Run: python -X utf8 tools/rc_yama/specs/재활_rc_merge.py [--apply]"""
import sys
P = '재활의학_기말핵심_기출마스터북.html'
def h(n): return '<span class="rc-h">' + '♥' * n + '</span>'
def row(k, v): return f'<tr><th class="sub-k">{k}</th><td class="sub-v">{v}</td></tr>'

R = [
# CSS: red hearts
('table.tbl td .rc-h{margin-right:3px}',
 '.rc-h{color:#c92a2a;font-weight:900;letter-spacing:-0.5px;margin:0 2px 0 1px;white-space:nowrap}table.tbl td .rc-h{margin-right:3px}'),
# ch1 국소지방 관련 근육
('이 지방 분포에 영향</td></tr>',
 '이 지방 분포에 영향 → ' + h(3) + '<strong>국소지방침착 쉬운 복부·골반·대퇴·상지 관련 근육: 복근·내외복사근·장요근·둔근·내전근·삼두근</strong> (골격·근육 충실하면 지방↓, 근육 빠지면 지방 낌)</td></tr>'),
# ch1 후만전만 약화근
('단축: 경추신근 / 장요근</td>',
 '단축: 경추신근 / 장요근 · ' + h(2) + '<strong>약화: 경추굴근·흉추기립근·외복사근</strong></td>'),
# ch1 sway-back
('흉추 과후만 · 골반 후방경사 · 체간 후방변위<br/>단축: 슬굴근 / 내복사근 상부</td>',
 '경추 과전만 + 흉요추 long curve(흉추 굴곡↑) · ' + h(1) + '<strong>요추 과소전만 · 골반 후방경사</strong> · 체간 후방변위 · 고관절/슬관절 과신전<br/>단축: 슬굴근 / 내복사근 상부 · ' + h(1) + '<strong>약화: 고관절굴근·외복사근·등상부 신근·경추굴근</strong></td>'),
# ch2 섭식 조절 중추
('<th class="sub-k">섭식 조절</th><td class="sub-v"><strong>시상하부</strong> (대뇌피질 X)</td>',
 '<th class="sub-k">섭식 조절</th><td class="sub-v"><strong>시상하부</strong> (대뇌피질 X) — ' + h(3) + '<strong>공복중추 · 포만중추</strong></td>'),
# ch2 세로토닌 (yama wins)
('<th class="sub-k">세로토닌↓</th><td class="sub-v">우울 · 폭식 · 야식증 연관</td>',
 '<th class="sub-k">세로토닌</th><td class="sub-v">' + h(3) + '<strong>세로토닌↓ → 우울증·불안증·식욕증가</strong> / 세로토닌↑ → 식욕감소 (폭식·야식증 연관) · 카테콜아민 = 지방분해</td>'),
# ch2 비만과 질병 요약
('<tr><td><strong>비만 관련 질환</strong></td><td class="has-sub-tbl"><table class="sub-tbl"><tbody><tr><th class="sub-k">① 고혈압</th>',
 '<tr><td><strong>비만 관련 질환</strong></td><td class="has-sub-tbl"><table class="sub-tbl"><tbody>'
 + row('개요', 'BMI↑ → 사망률↑. ' + h(3) + '<strong>제2형 당뇨병·심혈관질환·고혈압·유방암·대장암 등 치명적 합병증 위험↑</strong> + 요통·관절염·수면무호흡·불임 등 만성질환 · 사회적 낙인·심리적 고립')
 + '<tr><th class="sub-k">① 고혈압</th>'),
# ch2 대사증후군 정의/인슐린저항성
('기저 병리: <strong>인슐린 저항성</strong>에 의한 전신 만성 염증 상태 (심혈관질환 최중요 위험인자).</p>',
 '<strong>정의</strong>: 고혈압·복부비만·고지혈증·혈당조절장애 등 대사이상 질환의 집합 (시험 단골). 기저 병리: <strong>인슐린 저항성</strong>에 의한 전신 만성 염증 상태 — 복부비만(내장비만↑)은 2형 당뇨·고혈압·고중성지방혈증 위험인자이자 <strong>심혈관질환 최중요 위험인자</strong>.<br/><strong>인슐린 저항성</strong> = 인슐린의 혈당 저하 기능↓로 세포가 포도당을 연소 못함: 복부비만·운동부족·열량과잉 → 인슐린 수용체 부족·인슐린/수용체 항체 → 저항성 → 과인슐린혈증 → 고혈압·고지혈증·심장병·당뇨.</p>'),
# ch2 사상 태양인·소음인
('태양인·소음인은 비만 가능성 적음)</td>',
 h(1) + '태양인·소음인은 心(심)·肺(폐)·腎(신) 등 소모·배설 장기가 강해 비만 가능성 적음)</td>'),
# ch2 산후비만 예방
('조리 후 6개월 내 감량 계획 중요;',
 '조리 후 6개월 내 감량 계획 중요; <strong>예방</strong>: 임신 전 적정 체중·임신 중 체중증가 권고 준수·균형식/운동, ' + h(2) + '<strong>산후 적절한 열량섭취와 운동</strong>, ' + h(2) + '<strong>산후 부종·체지방 감소를 목표</strong>;'),
# ch2 고탄수화물 단점
('전통적으로 체중감량보다 <strong>심장병 예방</strong> 권장 (Ornish[식이만] vs Pritikin[식이+운동])',
 '전통적으로 체중감량보다 <strong>심장병 예방</strong> 권장 (Ornish[식이만] vs Pritikin[식이+운동]) · 단점: ' + h(2) + '<strong>LDL뿐 아니라 HDL-콜레스테롤도 감소</strong>'),
# ch2 체중조절 운동 7원칙
('<th class="sub-k">방법·빈도</th><td class="sub-v">전신 큰 근육 · 생활 속 운동 · 개인 맞춤, 3~4회/주 (5일 운동 + 1~2일 휴식 최고)</td></tr>',
 '<th class="sub-k">방법·빈도</th><td class="sub-v">전신 큰 근육 · 생활 속 운동 · 개인 맞춤, 3~4회/주 (5일 운동 + 1~2일 휴식 최고)</td></tr>'
 + row('<strong>체중조절 운동 7원칙</strong>', '① ' + h(2) + '자신의 운동 능력 고려 ② ' + h(2) + '유산소·지구성·전신 큰 근육 운동 ③ ' + h(2) + '강도 낮게·시간 길게(60분/일·5일/주) ④ 천천히 단계별 ⑤ ' + h(2) + '아침 운동 ⑥ 운동 교환표(200~300kcal 소비) ⑦ ' + h(2) + '생활 속 운동(계단·걷기·좋아하는 운동), 최대맥박수의 50~60%')),
# ch2 최대여유심박수 + 예시
('<tr><td><strong>목표 심박수 공식</strong></td><td>[강도(%) × (최대심박수 - 안정시 심박수)] + 안정시 심박수<br/><em>(예:',
 '<tr><td><strong>목표 심박수 공식</strong></td><td>' + h(3) + '<strong>최대여유심박수(HRmax reserve) = 최대심박수 − 안정시 심박수</strong> (안정시 = 아침 기상 직후 누운 채 요골동맥 1분)<br/>[강도(%) × (최대심박수 - 안정시 심박수)] + 안정시 심박수<br/><em>(예: 40세 일반 남성·안정시 70·50% → 0.5×(180-70)+70 = <strong>125회/분</strong>;'),
# ch3 수치료 주의 (yama + exam)
('<td><strong>치료 중 계속 온도를 확인</strong>(화상·한랭 손상 예방). 한기(족욕 24℃ 이상)·한냉과민·',
 '<td>' + h(2) + '<strong>열상·화상: 치료 전 물의 온도 측정 · 시계로 치료시간 준수</strong> (기출 정답 문장 = "치료 중 계속 온도를 확인"). 한기(족욕 24℃ 이상)·' + h(2) + '<strong>한냉과민(발적·부종·담마진·국소 온도↑·심하면 실신 → 손이나 목부위부터 서서히 적용)</strong>·'),
('<strong>열쇠약/열허탈(37℃ 이상 지속 발한탈수·수분/전해질 손실·비타민 B1 결핍 아님)</strong>',
 h(2) + '<strong>열허탈 = 37℃ 이상 지속 시 발한과다·체액 손실 / 열쇠약 = 고열 적용으로 Vitamin B1 결핍</strong>'),
# ch4 EST 금기 금속
('뇌/상경추(발작)·DVT</strong></td></tr>\n<tr><td><strong>2. TENS</strong>',
 '뇌/상경추(발작)·DVT</strong>·' + h(1) + '<strong>금속</strong></td></tr>\n<tr><td><strong>2. TENS</strong>'),
# ch5 Hot pack (yama numbers; exam note)
('규산겔/벤토나이트 <strong>70~80℃ 가열</strong>(100℃ X) → <strong>타월 6~7겹</strong> 감싸 환부 접촉 <strong>40~45℃</strong>(60℃ X) 30분(비닐=건열)',
 '규산겔/벤토나이트 ' + h(3) + '<strong>80℃ 정도 가열</strong>(기출 70~80℃, 100℃ X) → ' + h(3) + '<strong>타월 6~7겹</strong> 감싸 ' + h(3) + '<strong>접촉 40℃ 정도</strong>(60℃ X) → ' + h(1) + '타월·플라스틱 덮개로 덮어 30분(비닐=건열)'),
# ch5 Paraffin
('용점 50℃ 왁스:올리브/미네랄오일=<strong>7:1</strong>, <strong>45~54℃</strong>(38~44℃ X). <strong>피막 두께 1/4~1/2인치</strong>까지 담갔다 빼기(6~10회) 후 랩/타월 보온 15~20분',
 h(1) + '<strong>초(왁스):미네랄 오일 = 7:1</strong>, ' + h(1) + '<strong>50~54℃ 유지</strong>(38~44℃ X). 침적법(일반적)/붓칠법: ' + h(1) + '<strong>피막 두께 1/4~1/2인치</strong>까지 6~10회 반복 → ' + h(1) + '랩/타월 보온 15~20분'),
# ch5 IR pre-heating
('아급성/만성 외상(<strong>급성 X</strong>)·욕창 건조.',
 '아급성/만성 외상(<strong>급성 X</strong>)·욕창 건조·' + h(3) + '<strong>신체검사·마사지·수동운동 전 사전 가열</strong>.'),
# ch5 Ice pack principles
('수건 한 겹 대고 <strong>10~20분</strong>(20분 초과 동상 위험)</td>',
 '수건 한 겹 대고 <strong>10~20분</strong>(20분 초과 동상 위험). 원리: 혈관수축→부종 억제 · 신경전도속도↓→통증 차단 · 대사율↓→조직손상 예방 · 근방추 반응 억제</td>'),
# ch5 MW contraindication vs caution
('<strong>금기: 체내 금속물 삽입 시 가장 주의(절대 금기, 과열 화상)</strong>·<strong>무통각 신경마비</strong>·<strong>악성종양</strong>·<strong>중등도 이상 부종</strong>·<strong>6세 미만 소아</strong>·성장골단·남성생식선·눈(보호 필수)·반창고 위 조사 주의.',
 '<strong>금기</strong>: ' + h(3) + '<strong>악성종양</strong>·조혈조직·' + h(3) + '<strong>중등도 이상 부종</strong>·출혈성/혈우병·결핵·' + h(3) + '<strong>무통각 신경마비</strong>·' + h(3) + '<strong>노령자·6세 미만 유아</strong>. <strong>주의</strong>: ' + h(3) + '<strong>금속체 위 조사</strong>(기출: 체내 금속물 = 절대 금기, 과열 화상)·뼈 돌기·젖은 물건/반창고 위·성장골단·남성생식선·두꺼운 피하지방·발한부위·' + h(3) + '<strong>눈(가리고 조사)</strong>.'),
# ch5 통전약물 금기/주의
('<strong>금기: 화상 상처부위(개방성 피부손상)</strong>·심박조율기·임신·금속 임플란트.',
 '<strong>금기</strong>: ' + h(3) + '<strong>피부 병변 부위</strong>(화상 상처 등 개방성 피부손상 — 기출 정답 "화상 상처부위")·심박조율기·부정맥 환자 심장 근처·임신·금속 임플란트. <strong>주의</strong>: ' + h(3) + '<strong>전극을 피부에 직접 부착 → 피부 자극·홍반·화상 위험</strong>.'),
# ch5 UV
('<strong>급성 화상(비적응증)</strong> · 광과민 · 피부암 · 시트러스 오일 · 백내장(눈 보호 필수)</td></tr>',
 '광과민증·광과민 유발 약물/외용제(시트러스 오일) · 피부암/전암성 병변 과거력 · 눈 수술 후 회복기/백내장 (기출: 화상은 자외선 적응증 아님)</td></tr>'
 + row('<strong>주의</strong>', h(3) + '<strong>결막염 → 특수 안경으로 눈 보호</strong> · ' + h(3) + '<strong>화상 → 피부가 석영수은등 뜨거운 부분에 닿지 않게</strong> · 과다용량(발적·궤양·물집)·전기쇼크·PUVA 위장장애/간독성')),
# ch5 laser
('성장골단 · <strong>눈 보안경 필수</strong></td></tr>',
 '성장골단</td></tr>' + row('주의', '안구 손상(실명) → 치료자 보안경 + ' + h(2) + '<strong>환자 eye shield 착용</strong>')),
# ch5 부항 흡착법 + 개요
('<th class="sub-k">흡착법</th><td class="sub-v">유리관 · 추기관 · 배기관법</td>',
 '<th class="sub-k">개요</th><td class="sub-v">罐內(관내) 공기 제거 → 음압 → 흡착·충혈·어혈 → 진단·예방·치료. <strong>분압차로 병리적 산물 痰飮(담음)·瘀血(어혈) 체외 배출</strong>; 외상성뿐 아니라 <strong>폐결핵·고혈압·당뇨병 등 내과 질환</strong>까지 활용</td></tr><tr><th class="sub-k">흡착법</th><td class="sub-v">火罐法(화관법: 알코올 솜 연소·화상 주의) · 水罐法(수관법: 죽관 끓는 물) · <strong>排氣罐法(배기관법: 抽氣法(추기법), 흡인기, 임상 다용)</strong></td>'),
('<strong>흡착 후 즉시 손목 힘으로 발관 → 조홍색/홍자색까지 반복</strong>',
 h(3) + '<strong>흡착 후 즉시 손목 힘으로 발관</strong> → ' + h(3) + '<strong>피부가 潮紅色(조홍색)이 되도록 반복</strong> (사지위약·국소 마목)'),
# ch6 절식 (yama: 자극·과격운동 삼감 = 단식기)
('<strong>1일 4km 보행 활력 유지</strong>,',
 h(2) + '<strong>1일 4km 보행 활력 유지</strong>, ' + h(1) + '<strong>자극적·감정적인 것과 과격한 운동 삼감</strong>,'),
('③ <strong>복식기(단식일수의 2배 점증식! 자극적·감정적 행동 및 과격 운동 삼감</strong>, 4km 보행은 단식기!)',
 '③ <strong>복식기</strong>(' + h(2) + '<strong>단식일수의 2배 점증식!</strong> ' + h(1) + '단식 중 신체 변화 회복기 — 합병증 가능성 많아 주의; 4km 보행·자극/과격운동 삼감은 단식기 — 기출 해설은 복식기로도 서술)'),
# ch6 AK
('<strong>整體觀(정체관)·심신의학·조화와 통일 추구·근육과 경락의 연관관계</strong> (근육학과 내과학의 조화 X), 건강삼각형=음양오행 조화',
 'AK-한의학 연관성 4: ' + h(1) + '<strong>整體觀(정체관)</strong> · ' + h(1) + '<strong>조화와 통일 추구</strong>(건강삼각형=음양오행 조화) · ' + h(1) + '<strong>근육학과 내과학의 조화</strong>(호르몬·혈액·신경·임파액이 근육을 내장과 연계) · ' + h(1) + '<strong>근육과 경락의 연관관계</strong>(폐경락=삼각근·전거근 등)'),
# ch6 기능의학 5 areas
('① 동화/이화/배설/흡수 ② <strong>면역/염증 불균형</strong> ③ <strong>장내미생물 불균형</strong>(장=제2의 면역기관!) ④ <strong>산화적 스트레스</strong>/미토콘드리아 ⑤ <strong>호르몬/신경전달물질 불균형</strong> ⑥ 구조적·심리/영적 불균형 (참고: <strong>조혈과 파혈 불균형 X</strong>)',
 '5가지: ① ' + h(2) + '<strong>호르몬·신경전달물질 불균형</strong> ② ' + h(2) + '<strong>산화 스트레스·미토콘드리아 병변</strong> ③ 해독·생체변환 불균형 ④ ' + h(2) + '<strong>면역·염증 불균형</strong> ⑤ 소화기 기능부전 및 ' + h(2) + '<strong>장내 미생물 불균형</strong>(장=제2의 면역기관!) (기출: 거리가 먼 것 = <strong>조혈과 파혈 불균형</strong>)'),
]

s = open(P, encoding='utf-8').read()
bad = 0
for o, n in R:
    c = s.count(o)
    if c != 1:
        print('COUNT', c, o[:70]); bad += 1
    else:
        s = s.replace(o, n)
print('edits', len(R), 'bad', bad)
if '--apply' in sys.argv and not bad:
    open(P, 'w', encoding='utf-8').write(s); print('written')
