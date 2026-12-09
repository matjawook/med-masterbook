# 방사선학: 줄글·나열 칸 → 하위표 (2026-12-10, 사용자 요청)
EDITS = [
dict(sec='sec-w1', a='AP,Lateral이기본(A/L).Serie', op='sub', new=[
    ('기본', '<strong>AP, Lateral</strong> (A/L)'),
    ('Series', '3판 이상 (AP · Lateral · Towne\'s view · Basal view), Submentovertex = basal view 관찰'),
    ('이용', '골절 · 금속 이물질 · 석회화 · 터어키안(sella turcica) 변화 · 뇌압 상승'),
]),
dict(sec='sec-w1', a='Nasion(비근점)–안결절(tubercul', op='sub', new=[
    ('정의', 'Nasion(비근점)–안결절(tuberculum sellae) 선 ∠ 안결절–대후두공 전연(clivus 하단) 선'),
    ('정상', '<strong>132°~140°</strong> (성인 129±6°, 소아 127±5°)'),
    ('<strong>편평두개저 (Platybasia)</strong>', '<strong>&gt; 143°</strong>'),
    ('위험', 'Basilar invagination/impression 시 뇌간 압박'),
]),
dict(sec='sec-w1', a='봉합선:지그재그·구불구불/골절:날카롭게(sh', op='sub', new=[
    ('<strong>봉합선</strong>', '지그재그 · 구불구불'),
    ('<strong>골절</strong>', '날카롭게(sharp) 갈라짐'),
    ('<strong>혈관 groove</strong>', '경막동맥 · 판간정맥 자국, 밑으로 갈수록 가늘어짐'),
]),
dict(sec='sec-w2', a='♥합병증0.16%보고(국소:혈종·내막파열·가', op='set', new=
    '<strong>♥ 합병증 0.16% 보고</strong>' + SUB(
        ('국소', '혈종 · 내막파열 · 가성동맥류'),
        ('전신', '조영제 과민반응 · 신장손상'),
        ('뇌', '색전 · 뇌경색 · TIA &lt;2%, 혈관손상 1%'))),
dict(sec='sec-w3', a='장관골honeycomb/두개골sunburst', op='sub', new=[
    ('장관골', 'honeycomb'),
    ('두개골', '<strong>sunburst spiculation</strong>'),
    ('척추체', '<strong>vertical striation</strong>'),
]),
dict(sec='sec-w3', a='①고령②큰출혈(천막위>5cm,후두개와>3cm', op='sub', new=[
    ('①', '고령'),
    ('②', '큰 출혈 (천막위 &gt;5 cm, 후두개와 &gt;3 cm)'),
    ('③', '뇌간 출혈 (24시간 내 사망률 75%)'),
    ('④', '뇌실내 파급 (사망률 58~78%)'),
]),
dict(sec='sec-w5', a='TIA(24시간이내회복)/RIND(24시간~', op='sub', new=[
    ('<strong>TIA</strong>', '24시간 이내 회복'),
    ('<strong>RIND</strong>', '24시간~3주 내 완전 회복'),
    ('<strong>Stroke</strong>', '3주 이상 지속'),
]),
dict(sec='sec-w5', a='♥증상유발혈관기형중최다.20~40대출혈(50', op='sub', new=[
    ('빈도', '<strong>♥ 증상 유발 혈관기형 중 최다</strong>'),
    ('임상', '20~40대 출혈(50%) · 두통 · 간질'),
    ('구조', '핵(<strong>nidus</strong>) + 확장 동맥/정맥, <strong>내부 정상 뇌조직 없음</strong>'),
    ('MRI', '빠른 혈류 → <strong>flow void (honeycomb / bag of black worm)</strong>, 종괴효과 거의 없음'),
    ('DSA', '조기 유출정맥 · 동정맥 단락 (치료 전제 시행)'),
]),
dict(sec='sec-w5', a='♥MRI에서가장빈번한혈관기형.60%간질,30', op='sub', new=[
    ('빈도', '<strong>♥ MRI에서 가장 빈번한 혈관기형</strong> — 60% 간질, 30~50% 다발성'),
    ('구조', '<strong>내부 정상 뇌조직 없음</strong> (cf. telangiectasia는 있음)'),
    ('DSA', '<strong>♥ 혈관촬영(DSA) 정상</strong>!'),
    ('MRI', '<strong>♥ 다양한 stage blood clots + 주변 hemosiderin rim (mulberry/오디 모양)</strong>'),
    ('GRE', '<strong>Blooming artifact</strong> (실제보다 크고 선명)'),
    ('증상', 'Low flow/pressure → 파괴보다 압박 증상'),
]),
dict(sec='sec-w6', a='2~8세소아후두개와최다악성종양(제4뇌실천정기', op='sub', new=[
    ('호발', '<strong>2~8세 소아 후두개와 최다 악성종양</strong> (제4뇌실 천정 기원)'),
    ('CT', '조영전 <strong>고음영 midline mass</strong> → 조영후 <strong>강하고 균일한 조영증강</strong>'),
    ('동반', '<strong>90% 수두증</strong>, 석회화 드묾(10%)'),
    ('전이', '<strong>Spinal CSF seeding(30~50%, ice sugar) → 조영후 spinal MRI 필수</strong>'),
]),
dict(sec='sec-w6', a='뇌종양15%.호발:피질–백질경계(cortic', op='sub', new=[
    ('빈도', '뇌종양 15%'),
    ('호발', '<strong>피질–백질 경계(corticomedullary junction)</strong> &gt; 심부 뇌실질 &gt; 뇌간'),
    ('영상', '다발성 · 심한 부종 · T1 저/T2 고 · 불균일/환상 조영증강'),
    ('원발', '성인(폐·유방·전립선·간·신장) / 소아(신경아세포종·림프종/백혈병)'),
    ('<strong>성인 후두개와 최다</strong>', '<strong>① 전이암 ② 혈관모세포종</strong>'),
]),
dict(sec='sec-w7', a='정상신호:♥피질골(T1·T2저)·♥해면골(T', op='set', new=
    '<strong>정상 신호</strong>' + SUB(
        ('♥ <strong>피질골</strong>', 'T1·T2 저'),
        ('♥ <strong>해면골</strong>', 'T1 고 · T2 저'),
        ('♥ <strong>수핵/내측섬유</strong>', 'T1 저 · T2 고'),
        ('♥ <strong>외측섬유/종인대</strong>', 'T1·T2 저'),
        ('♥ <strong>CSF</strong>', 'T1 저 · T2 고'))
    + '<strong>디스크(추간판 탈출증) 5대 소견</strong>' + SUB(
        ('①', '♥ Disc space narrowing'),
        ('②', '♥ <strong>Decrease in nucleus pulposus signal</strong> (수핵 신호 감소, 증가 아님)'),
        ('③', '♥ Effacement of epidural fat'),
        ('④', '♥ Posterior protrusion of nucleus'),
        ('⑤', '♥ Distortion of thecal sac'))),
dict(sec='sec-w7', a='ModicI:T1저/T2고—혈관·섬유조직,염', op='sub', new=[
    ('<strong>Modic I</strong>', 'T1 저 / T2 고 — 혈관·섬유조직, 염증·부종 (<strong>요통 연관성 최다</strong>)'),
    ('<strong>Modic II</strong>', 'T1 고 / T2 고(중간~고) — 골수의 지방화'),
    ('<strong>Modic III</strong>', 'T1 저 / T2 저 — 광범위한 골경화(sclerosis)'),
]),
dict(sec='sec-w9', a='세계학계최다인정(1962TW1→1975TW2', op='sub', new=[
    ('위상', '세계 학계 최다 인정 (1962 TW1 → 1975 TW2 → 2001 TW3)'),
    ('방법', '<strong>♥ 좌측 손목뼈(요골·척골·단골 = RUS)</strong> 발달 등급 점수 합계(0~1000) → 개월 단위 골연령 · 최종예측키'),
    ('측정 가능 연령', '<strong>남 4~16.9세 / 여 4~13.9세</strong> (월경 시 9~14.9세), 너무 어리거나 많으면 적용 불가'),
]),
dict(sec='sec-w9', a='①골위축②감염③무혈성괴사④지연유합(치료지속시', op='sub', new=[
    ('①', '골위축'),
    ('②', '감염'),
    ('③', '무혈성 괴사'),
    ('④', '지연유합(치료 지속 시 유합 가능) / 불유합(유합 기전 정지)'),
    ('⑤', '성장장애'),
    ('⑥', '국소 화골성 근염'),
    ('⑦', '연부조직 손상'),
    ('⑧', '부정유합 (각형성 · 회전 · 지단축)'),
]),
dict(sec='sec-w9', a='①♥가관절(pseudoarthrosis)②♥', op='sub', new=[
    ('①', '<strong>♥ 가관절 (pseudoarthrosis)</strong>'),
    ('②', '<strong>♥ 골절편 이동 (motion)</strong>'),
    ('③', '<strong>♥ 가골 형성 안 됨 (absence of calcified callus)</strong>'),
    ('④', '골절 단면 <strong>♥ 평활(smooth) · ♥ 경화(sclerotic) · 상아질화(eburnation) · 위축</strong>'),
    ('⑤', '섬유성 유합 (fibrous union)'),
]),
dict(sec='sec-w9', a='연령별검사부위:6세이전(왼손)·학령기(손·주', op='sub', new=[
    ('<strong>연령별 검사 부위</strong>', '6세 이전(왼손) · 학령기(손·주관절) · 성장 종료기(견관절 · ♥♥ <strong>관골(pelvis)</strong>)'),
    ('♥ <strong>Risser sign</strong>', '골반 장골능(iliac crest) 골단 ASIS→PSIS 5등분 (Stage 4 = 척추성장 종결, Stage 5 = 상체 성장 종료)'),
    ('♥ <strong>Sauvegrain (1962)</strong>', '주관절(팔꿈치) 골연령 평가'),
    ('♥ <strong>종골 성장판 출현</strong>', '남자 9세, 여자 7세'),
]),
dict(sec='sec-w10', a='♥수근골골절1위(75~90%).FOOSH과신', op='set', new=
    '<strong>♥ 수근골 골절 1위(75~90%)</strong>' + SUB(
        ('기전 · 소견', 'FOOSH 과신전, <strong>Snuff box 압통</strong>'),
        ('촬영', '<strong>Ulnar deviation view</strong> (stress view) 유리'),
        ('예후', '역행성 혈류(원위→근위) → <strong>근위 1/3 골절(20%)은 AVN·불유합 고위험</strong> / 중간 Waist 65~70% 최다 / 원위 10% 예후 양호'))),
dict(sec='sec-w11', a='♥ASIS(전상장골극):Sartorius(봉', op='sub', new=[
    ('♥ <strong>ASIS (전상장골극)</strong>', 'Sartorius (봉공근)'),
    ('♥ <strong>AIIS (전하장골극)</strong>', 'Rectus femoris (대퇴직근, 축구 킥)'),
    ('<strong>Ischial tuberosity (좌골결절)</strong>', 'Hamstring (슬괵근)'),
    ('<strong>Lesser trochanter (소전자)</strong>', 'Iliopsoas (장요근)'),
]),
dict(sec='sec-w12', a='♥Oldage/♥Calcium↑/♥Renal', op='sub', new=[
    ('<strong>O</strong>', '<strong>♥ Old age</strong>'),
    ('<strong>C</strong>', '<strong>♥ Calcium↑</strong>'),
    ('<strong>R</strong>', '<strong>♥ Renal failure</strong>'),
    ('<strong>A</strong>', '<strong>♥ Anemia</strong>'),
    ('<strong>B</strong>', '<strong>♥ Bone lytic lesions</strong>'),
]),
dict(sec='sec-w12', a='골막반응:연결형(♥양성종양·악성초기·감염)v', op='sub', new=[
    ('<strong>골막반응</strong> 연결형', '♥ 양성 종양 · 악성 초기 · 감염'),
    ('<strong>골막반응</strong> 절단형', '빠른 침습·악성: Sunburst · Lamellated/Onion peel · <strong>Codman triangle</strong>[가장 악성]'),
    ('<strong>기질 석회화</strong>', '유골기질(균질 고음영) / 연골기질(점상·환형) / 섬유기질(♥ <strong>석회화 침착 없음</strong>, 저음영)'),
]),
dict(sec='sec-w13', a='①♥골극형성(osteophyte)②골경화(e', op='sub', new=[
    ('①', '<strong>♥ 골극형성 (osteophyte)</strong>'),
    ('②', '골경화 (eburnation)'),
    ('③', '<strong>♥ 비대칭(asymmetric) 관절강 협착</strong>'),
    ('④', '연골하 포낭 (geode)'),
    ('⑤', '<strong>♥ 관절내·주변부 골화</strong>'),
]),
dict(sec='sec-w13', a='♥영아형(선천성):양측대칭골수염·골막염·골연', op='sub', new=[
    ('♥ <strong>영아형 (선천성)</strong>', '양측 대칭 골수염·골막염·골연골염 / ♥ <strong>Wimberger(cat-bite sign)</strong> = 경골 <strong>근위부</strong> 골간단 내측부 파괴(원위부 아님), Hutchinson tooth'),
    ('♥ <strong>지연형 (선천성)</strong>', '♥ <strong>칼모양(saber shin)</strong> 경골 전면 경화·만곡'),
    ('<strong>후천성</strong>', '골경화 · 비후 · 고무종(gumma) · Charcot 관절'),
]),
dict(sec='sec-w13', a='♥골다공증:WHO진단기준T-score≤-2.', op='sub', new=[
    ('♥ <strong>골다공증</strong>', 'WHO 진단 기준 <strong>T-score ≤ -2.5</strong>'),
    ('♥ <strong>골연화증 / 구루병</strong> (p.748)', '무기질 침착 장애, Looser\'s zone(가성골절), ♥ <strong>Rugger-Jersey spine</strong>'),
    ('♥ <strong>부갑상선기능항진증</strong> (p.753)', '골막하 골흡수(수지 요측), Brown tumor, ♥ <strong>Rugger-Jersey spine</strong>'),
    ('♥ <strong>신성 골이영양증</strong> (p.756)', '골연화 + 이차성 부갑상선항진 + 골경화 (♥ <strong>Rugger-Jersey spine</strong>)'),
]),
]
