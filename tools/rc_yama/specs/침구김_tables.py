# 침구의학김: 줄글·나열 칸 → 하위표 (2026-12-10 후속; 플래시카드·혈위 pill 칸 제외)
EDITS = [
dict(sec='sec-ch3', a='변비(constipation)·실금(incontinence)·뇨폐', op='sub', new=[
    ('소화·배설', '변비(constipation) · 실금(incontinence) · 뇨폐(urinary retention) · 오심(nausea) · 구건(dry mouth)'),
    ('<strong>구음장애 + 연하곤란</strong>', '<strong>구음장애(dysarthria) + 연하곤란(교수님 강조!)</strong>'),
    ('시각', '시야 흐림(blurred vision) · 복시(diplopia)'),
    ('기타', '저혈압(hypotension) · 피부발진(skin rash) · 진전(tremor)'),
]),
dict(sec='sec-ch6', a='Brainstem:호흡(breathing)·혈압', op='sub', new=[
    ('<strong>Brain stem</strong>', '호흡(breathing) · 혈압(blood pressure) · 심박(heartbeat) · 연하(swallowing) · 의식(consciousness)'),
    ('침구과 중요 혈관', '<strong>vertebral artery</strong>'),
    ('운동장애 심한 부위', '<strong>internal/external capsule</strong>'),
]),
dict(sec='sec-ch6', a='①경동맥초음파·②CT(뇌출혈급성기', op='sub', new=[
    ('①', '<strong>경동맥 초음파</strong>'),
    ('②', '<strong>CT</strong> (뇌출혈 급성기 확인 가능 / 뇌경색은 급성기 12~24h 정상 → 1~3일 후 저음영)'),
    ('③', '<strong>MRI</strong> (예민)'),
    ('④', '<strong>뇌혈관 조영술(Angiography)</strong>'),
]),
dict(sec='sec-ch6', a='(r/o동안신경마비)4대증상', op='sub', new=[
    ('감별', '<strong>r/o 동안신경마비</strong>'),
    ('4대 증상', '<strong>동공 수축(Miosis) · 안검하수(Ptosis) · 무한증(Anhidrosis) · 안구함몰(Enophthalmos)</strong>'),
    ('원인', '목 동맥 박리(응급), Pancoast 종양 등'),
]),
dict(sec='sec-ch6', a='적절한혈압유지:초기생리적혈압상승', op='sub', new=[
    ('<strong>적절한 혈압 유지</strong>', '초기 생리적 혈압 상승을 무조건 떨어뜨리면 뇌관류압 저하 → 경색 범위 확장 (아주 높지 않으면 강압 X)'),
    ('약물', '혈전용해제(IV tPA 3시간 내 / IA UK 3~12시간 내), 항혈소판제, 항응고제'),
]),
dict(sec='sec-ch6', a='뇌압빼고혈압강하가최우선', op='sub', new=[
    ('<strong>최우선</strong>', '<strong>뇌압 빼고 혈압 강하가 최우선</strong>!'),
    ('뇌압 강하제', '<strong>고삼투압제제(만니톨·세롤), 이뇨제(furosemide)</strong>'),
    ('예후', '초기엔 뇌출혈이 더 위험하나 예후는 뇌출혈이 더 좋음'),
]),
dict(sec='sec-ch6', a='가장큰원인=뇌동맥류(꽈리모양)파열', op='sub', new=[
    ('<strong>가장 큰 원인</strong>', '<strong>뇌동맥류(꽈리모양) 파열 ★</strong> (결찰술·코일 제거)'),
    ('치료 핵심', '뇌압조절 · 재출혈 예방 · <strong>혈관연축 억제(colloid · albumin · nimodipine)</strong> · 항경련제 투여'),
]),
dict(sec='sec-ch6', a='척수·연수내空洞(공동)형성', op='sub', new=[
    ('병변', '척수·연수 내 空洞(공동) 형성 (하부경추·상부흉추 호발)'),
    ('<strong>해리성 감각소실</strong>', '통각·온도감각 소실 / 촉각·진동감각 보존'),
    ('운동', '하부운동신경원장애'),
]),
]
