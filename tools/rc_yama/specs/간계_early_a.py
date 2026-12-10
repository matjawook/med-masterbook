# 간계 p.6-54 (1~2주차, sec-m1·m2·m3) ♥ 보강 (2026-12-11)
H13 = '♥' * 13
HEARTS = []
EDITS = [
 # sec-m1 알코올
 dict(sec='sec-m1', a='♥♥♥중추신경계', exact=True, op='rep', old='♥♥♥<strong>중추', new='♥♥♥♥<strong>중추'),
 dict(sec='sec-m1', a='♥♥고농도(20%이상)', exact=True, op='rep', old='♥♥ 고농도', new='♥♥♥ 고농도'),
 dict(sec='sec-m1', a='흡수부위', exact=True, op='set', new='♥ 흡수 부위'),
 dict(sec='sec-m1', a='알코올대사의약90%담당', op='rep', old='♥<strong>알코올 대사의 약 90%', new='♥♥<strong>알코올 대사의 약 90%'),
 dict(sec='sec-m1', a='대사극히미미', op='set', new='♥<strong>대사 극히 미미 → 무시해도 좋다!</strong> (ADH·MEOS가 대사의 대부분)'),
 dict(sec='sec-m1', a='만성음주시후천적으로활성↑', op='rep', old='<strong>만성 음주 시 후천적으로', new='♥♥<strong>만성 음주 시 후천적으로'),
 dict(sec='sec-m1', a='독성물질—숙취·간손상유발', op='rep', old='<strong>독성물질', new='♥<strong>독성물질'),
 dict(sec='sec-m1', a='TCA회로·지방산산화억제', op='rep', old='TCA 회로', new='♥TCA 회로'),
 dict(sec='sec-m1', a='1일약160g이상섭취시ADH대사로', op='row', new=''),  # placeholder replaced below
 dict(sec='sec-m1', a='AST·ALP가벼운상승', op='rep', old='AST·ALP 가벼운 상승, <strong>GGT', new='♥AST·ALP 가벼운 상승(♥AST가 ALT보다 대개 크며 ♥AST 400까지 상승 가능), ♥<strong>GGT'),
 dict(sec='sec-m1', a='AST·ALP·GGT·ALT·TG·콜레스테롤', op='rep', old='AST·ALP·GGT', new='♥AST·ALP·GGT'),
 dict(sec='sec-m1', a='항산화비타민E', op='rep', old='항산화 비타민 E</strong>', new='항산화 비타민 E</strong> · ♥<strong>수분·전해질 교정</strong>'),
 dict(sec='sec-m1', a='음주욕구↓', op='rep', old='음주 욕구↓', new='♥음주 욕구↓'),
 # sec-m2 간경변 개요·분류
 dict(sec='sec-m2', a='黃疸(황달)·積聚(적취)·鼓脹(고창)', exact=True, op='set', new='♥<strong>黃疸(황달) · 積聚(적취) · 鼓脹(고창)</strong>'),
 dict(sec='sec-m2', a='지속·반복미만성간손상후', op='rep', old=['섬유조직 대체', '<strong>비가역적</strong>'], new=['♥섬유조직 대체', '<strong>비가역적</strong>. ♥병인과 무관하게 궁극적 조직 소견이 거의 같아져 증상도 비슷함']),
 dict(sec='sec-m2', a='(1)형태별분류', op='rep', old='<strong>(1) 형태별', new='♥<strong>(1) 형태별'),
 dict(sec='sec-m2', a='눌렀다올라오는속도느림', op='rep', old='♥복수, 족부종', new='♥♥복수, 족부종'),
 dict(sec='sec-m2', a='♥2.문맥압항진증', exact=True, op='rep', old='♥<strong>2.', new='♥♥♥<strong>2.'),
 dict(sec='sec-m2', a='비기능항진→', op='rep', old='♥♥비기능항진', new='♥♥♥비기능항진'),
 dict(sec='sec-m2', a='④치핵', op='rep', old='⑤ ♥복수', new='⑤ ♥♥복수'),
 dict(sec='sec-m2', a='간내혈관저항증가', op='rep', old='측부혈행로(shunt) 형성', new='측부혈행로(shunt) 형성(♥큰 정맥 간 혈류 저하 · 문맥-대정맥 측행로 형성 · 비장 등 장기 울혈)'),
 dict(sec='sec-m2', a='우리나라간경변의대부분', op='set', new='<strong>우리나라 간경변의 대부분(80%↑) = ♥♥만성 B형 · ♥♥C형 간염 유래</strong>'),
 dict(sec='sec-m2', a='♥역학', exact=True, op='rep', old='♥ 역학', new='♥♥ 역학'),
 dict(sec='sec-m2', a='대사성질환(혈색소증', op='rep', old=['♥<strong>윌슨병', '♥<strong>Budd-Chiari'], new=['♥♥<strong>윌슨병', '♥♥<strong>Budd-Chiari']),
 dict(sec='sec-m2', a='말로리(Mallory)소체', op='rep', old='♥말로리', new='♥♥말로리'),
 dict(sec='sec-m2', a='세균감염없는지속적간내담즙정체', op='rep', old='세균 감염 없는 지속적', new='세균 감염 없는 ♥지속적'),
 dict(sec='sec-m2', a='자가면역IgGAMA', op='rep', old='자가면역 <strong>IgG AMA', new='자가면역 ♥<strong>IgG AMA'),
 dict(sec='sec-m2', a='소양감·진한갈색뇨', op='rep', old=' · 곤봉상수지', new='</strong> · ♥<strong>곤봉상수지'),
 dict(sec='sec-m2', a='장기적이고심한우측울혈성심부전', op='rep', old='<strong>육두구간', new='♥<strong>육두구간'),
 dict(sec='sec-m2', a='5)희유형', op='row', new='<tr><td class="kc"><strong>검사 · 예후 (p.40~41)</strong></td><td class="has-sub-tbl"><table class="sub-tbl"><tbody>'
   '<tr><th class="sub-k">검사</th><td class="sub-v">♥혈액·간기능·내분비 검사 이상 시 간경변 의심 → 초음파·CT, <strong>간생검이 가장 정확</strong></td></tr>'
   '<tr><th class="sub-k">예후 불량 인자</th><td class="sub-v">빠르게 심해지는 황달 · 이뇨제에 반응 없는 복수 · 치료에 반응 없는 자발성 간성뇌병증 · 재발성 패혈증(복막염) · ♥♥<strong>PT 연장(간 합성기능 저하)</strong> · 반복되는 식도정맥류 출혈(70%↑ 재발) · 간암 발생</td></tr>'
   '</tbody></table></td></tr>'),
 # sec-m2 변증 (PDF p.42-43 원본 ♥×13 확인)
 dict(sec='sec-m2', a='1)氣滯虛寒型', op='rep', old='♥♥♥♥♥<br/>', new=H13 + '<br/>'),
 dict(sec='sec-m2', a='2)氣滯濕阻型', op='rep', old='♥♥♥♥♥<br/>', new=H13 + '<br/>'),
 dict(sec='sec-m2', a='3)熱鬱血瘀型', op='rep', old='♥♥♥♥♥<br/>', new=H13 + '<br/>'),
 dict(sec='sec-m2', a='4)濕鬱血瘀型', op='rep', old='♥♥♥♥♥<br/>', new=H13 + '<br/>'),
 dict(sec='sec-m2', a='淸熱利濕(청열이습)健脾除濕', op='rep', old='♥<strong>', new='♥♥<strong>'),
 dict(sec='sec-m2', a='淸血化瘀', op='rep', old='♥<strong>', new='♥♥<strong>'),
 dict(sec='sec-m2', a='인진청간탕가미청혈지혈제', op='rep', old='♥<strong>인진청간탕', new='♥♥<strong>인진청간탕'),
 dict(sec='sec-m2', a='蜘蛛狀血管腫(지주상혈관종)·手掌紅斑', op='rep', old='♥♥♥♥♥<strong>', new='♥♥♥♥♥♥♥<strong>'),
 dict(sec='sec-m2', a='♥♥♥♥♥面色萎黃(면색위황)', exact=True, op='rep', old='♥♥♥♥♥<strong>', new='♥♥♥♥♥♥♥<strong>'),
 # sec-m2 섭생
 dict(sec='sec-m2', a='강력한축수제(이뇨제)남용은금기', op='rep', old='<strong>강력한 축수제', new='♥<strong>강력한 축수제'),
 dict(sec='sec-m2', a='①복수·족부종', exact=True, op='set', new='① ♥♥복수·족부종'),
 dict(sec='sec-m2', a='배뇨장애심함', op='rep', old='♥♥ 배뇨', new='♥♥♥ 배뇨'),
 dict(sec='sec-m2', a='강력이뇨제장기', op='rep', old='♥♥ 강력', new='♥♥♥ 강력'),
 dict(sec='sec-m2', a='전해질균형주의', op='rep', old='♥♥<strong>전해질', new='♥♥♥<strong>전해질'),
 dict(sec='sec-m2', a='동물성단백질(육류·계란·어류)제한', op='rep', old='♥♥<strong>동물성', new='♥♥♥<strong>동물성'),
 # sec-m3 병발증
 dict(sec='sec-m3', a='문맥압항진→측부순환로', op='rep', old='측부순환로 →', new='♥측부순환로 →'),
 dict(sec='sec-m3', a='간경변유병률25~75%', op='rep', old=['간경변 유병률', '♥<strong>간경변 사망'], new=['♥♥간경변 유병률', '♥♥<strong>간경변 사망']),
 dict(sec='sec-m3', a='1)정맥류출혈', op='row', new='<tr><td>♥<strong>복수 (Ascites)</strong><br/>p.34</td><td>간경변 진행 시 저알부민혈증·문맥압 항진으로 복강 내 체액 저류</td><td>♥<strong>정확한 진단은 초음파</strong>, 경과 관찰은 복부둘레보다 <strong>체중 변화</strong>가 정확 · 염분·수분 제한, 이뇨제</td></tr>'),
 dict(sec='sec-m3', a='2/3이상장내세균', op='rep', old='2/3 이상 장내세균', new='♥2/3 이상 장내세균'),
 dict(sec='sec-m3', a='정의및분류(p.36,45)', op='row', new='<tr><td class="kc">♥♥♥<strong>임상증상 5단계 (Sherlock, p.36·51)</strong></td><td class="has-sub-tbl"><table class="sub-tbl"><tbody>'
   '<tr><th class="sub-k">Gr.1</th><td class="sub-v">혼란된 의식 · 기분/행동 변화 · 정신측정상 결함</td></tr>'
   '<tr><th class="sub-k">Gr.2</th><td class="sub-v">졸림(기면) · 부적절한 행동</td></tr>'
   '<tr><th class="sub-k">Gr.3</th><td class="sub-v">혼미하나 단순 명령은 따름 · 수지 진전 · 심한 혼란</td></tr>'
   '<tr><th class="sub-k">Gr.4</th><td class="sub-v">혼수, 깨울 수 없음</td></tr>'
   '<tr><th class="sub-k">Gr.5</th><td class="sub-v">깊은 혼수 · 통증 무반응 · 각막반사 소실 · 슬·과 간대경련</td></tr>'
   '</tbody></table></td></tr>'),
 # sec-m3 간성뇌병증
 dict(sec='sec-m3', a='肝厥證(간궐증)', exact=True, op='set', new='♥<strong>肝厥證(간궐증)</strong>'),
 dict(sec='sec-m3', a='간기능부전+문맥전신단락', op='rep', old='간기능부전 +', new='♥간기능부전 +'),
 dict(sec='sec-m3', a='전격성간염등', op='set', new='♥전격성간염 등 — 급속히 깊은 혼수에 빠져 수일~수주 지속, 치명적(♥75%↑ 수주 내 사망)'),
 dict(sec='sec-m3', a='간경변의만성간성뇌병증은가역적', op='app', new='· ♥감염·출혈·빈혈·진정제·과암모니아혈증·전해질 이상이 더해지면 다양한 뇌증상이 나타나며 호전·악화를 반복'),
 dict(sec='sec-m3', a='가벼운의식혼란·', op='rep', old='가벼운 의식혼란', new='♥가벼운 의식혼란'),
 dict(sec='sec-m3', a='서서히시작해거의알아차리지못함', op='rep', old='서서히 시작해', new='♥서서히 시작해'),
 dict(sec='sec-m3', a='운동감소', op='rep', old='안절부절·보챔', new='♥안절부절·보챔'),
 dict(sec='sec-m3', a='의식혼란명확', op='rep', old='지능황폐화', new='♥지능황폐화'),
 dict(sec='sec-m3', a='깨우기어렵거나통증에무반응', op='rep', old=['깨우기 어렵거나', '각막반사·심부건반사'], new=['♥깨우기 어렵거나', '♥각막반사·심부건반사']),
 dict(sec='sec-m3', a='현성간성뇌증은임상증상평가로진단', op='rep', old='현성 간성뇌증은 <strong>임상 증상 평가로 진단</strong>', new='♥현성 간성뇌증은 특이검사가 없어 <strong>임상 증상 평가로 진단</strong>'),
 dict(sec='sec-m3', a='★★간성뇌병증치료처치8대요약', op='rep', old='<strong>★★', new='♥<strong>★★'),
 dict(sec='sec-m3', a='장내단백분해를억제하고암모니아를제거하기위하여', op='rep', old='♥lactulose', new='♥♥lactulose'),
 dict(sec='sec-m3', a='암모니아공급원이되는', op='rep', old='♥♥♥♥♥<strong>단백질', new='♥♥♥♥♥♥<strong>단백질'),
 dict(sec='sec-m3', a='수분공급과저혈당을방지', op='rep', old='⑥ ♥♥<strong>수분 공급과 저혈당을 방지(열량 유지)하기 위해 포도당을 정맥주사</strong>한다.', new='⑥ ♥♥♥<strong>수분 공급과 저혈당을 방지(열량 유지)하기 위해 포도당을 정맥주사</strong>하거나 ♥<strong>열량 유지를 위한 식이(미음과 설탕물 혼합)</strong>를 한다.'),
]
# #10 NADH sub-table: add ④ 간손상 sub-row after the NADH row inside the same sub-table
EDITS = [e for e in EDITS if not (e['op'] == 'row' and e['new'] == '')]
