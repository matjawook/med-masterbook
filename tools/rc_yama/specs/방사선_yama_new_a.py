# Radiology RC yama NEW items, weeks 1-6 (brief_rad_a #18 #22 #25 #32 #38 #47 #48 #51 #59)
def R(label, body):
    return f'<tr><td><strong>{label}</strong></td><td>{body}</td></tr>'
def RS(label, *pairs):
    return f'<tr><td><strong>{label}</strong></td><td class="has-sub-tbl">{SUB(*pairs)}</td></tr>'

EDITS = [
    dict(sec='w1-2', a='수강(habenula)', op='app',
         new='<br/>★ 경막 석회화 부위 = <strong>falx · tentorium · petroclinoid ligament</strong> (꼭 알아두고 출혈과 감별).'),
    dict(sec='w2-1', a='CSF신호억제', op='app',
         new='<br/>신호강도: <strong>지방 &lt; 뇌백질(WM) &lt; 뇌피질(GM)</strong>, CSF는 억제되어 어두움 — T1·T2·FLAIR 3종 비교는 계속 강조.'),
    dict(sec='w2-2', a='CBF·CBV측정', op='rep', old='CBF·CBV 측정',
         new='♥ <strong>뇌조직의 혈역학적 상태(혈액이 얼마나 잘 통하는지) 평가</strong> — CBF·CBV 측정'),
    dict(sec='w3-1', a='IICP소아vs성인(p.73)', exact=True, op='row',
         new=R('♥ IICP 증상', '두통(headache) · 구역(nausea) · 구토(vomiting) · <strong>시신경유두부종(papilledema)</strong> · 혈압 증가 · 정신착란(confusion)')),
    dict(sec='w3-2', a='CT:급성(1~3일고음영)', op='row',
         new=RS('혈종 시기별 MR (표 4-1) — 중요!',
                ('Hyperacute (&lt;12hr)', 'oxy-Hb 세포내 · T1 Iso / T2 High / DWI High'),
                ('Acute (12hr~2일)', 'deoxy-Hb 세포내 · T1 Iso / T2 <strong>Low</strong> / DWI Low'),
                ('Early subacute (2~7일)', 'met-Hb 세포내 · T1 <strong>High</strong> / T2 Low / DWI Low'),
                ('Late subacute (1주~2개월)', 'met-Hb 세포외 · T1 High / T2 High / DWI High'),
                ('Chronic early', 'T1 High / T2 Mixed / DWI Mixed'),
                ('Chronic (&gt;2개월)', 'hemosiderin 세포외 · T1 Low / T2 High(가장자리 dark rim) / DWI Low'),
                ('순서', 'oxy-Hb → deoxy-Hb → met-Hb(세포막 용해) → hemosiderin. 24시간 이내 출혈은 MRI보다 <strong>CT가 민감</strong>'))),
    dict(sec='w5-1', a='소아반복TIA', op='row',
         new=RS('♥ 모야모야 영상 sign (p.178)',
                ('Ivy sign', 'FLAIR·조영 T1에서 연뇌막 측부혈관이 고랑 따라 구불구불 고신호 — 모야모야'),
                ('Brush sign', 'SWI에서 측뇌실에 수직인 두드러진 수질정맥 — 모야모야'),
                ('Puff of smoke', 'DSA에서 기저부 측부혈관이 연기 모양 — 모야모야'),
                ('♥ Berry sign', '<strong>모야모야와 무관</strong>(교수님 문제 정답: 가장 관련 없는 것)'))),
    dict(sec='w5-1', a='소아반복TIA', op='row',
         new=R('동맥경화증 호발 부위 (p.172) — 잘 막히는 곳', '가장 흔한 혈관 폐색 원인. 호발: <strong>총경동맥 분지부(carotid bifurcation)</strong> · 추골동맥 기시부, 한국인은 <strong>두개강내 중대뇌동맥(MCA)</strong>. 혈역학적 의미 있는 협착 ≥60%, 심한 혈류 감소 ≥90%.')),
    dict(sec='w5-1', a='Venousmalformation(정맥기형)', op='rep', old='Venous malformation(정맥기형)',
         new='Venous malformation(정맥기형 = venous anomaly·발달정맥기형: 배아 7~8주 정맥배액 잔존, 수질정맥이 확장된 중심정맥으로 수렴 = caput medusae)'),
    dict(sec='w6-1', a='Spinal CSF seeding', op='row',
         new=RS('종양 범위 평가 (p.205) — 시험 출제',
                ('가장 좋은 검사', '<strong>Gd 조영증강 T1WI</strong>(BBB 파괴·신생혈관). 단 교종은 조영증강 범위 밖 침윤 가능 → 조영 안 되는 low-grade astrocytoma는 <strong>T2WI 고신호 범위</strong>를 종양 범위로'),
                ('괴사 중심 + 조영증강 벽', '육안상 주된 종양 범위(GTV)'),
                ('주변부 부종', '전이암·양성 수막종 = 순수 혈관성 부종 / 교모세포종 = 보이지 않는 침윤 → 방사선 범위 넓게'),
                ('신경로(DTI)', '운동·언어 신경로의 밀림(displacement) vs 파괴(disruption) → 절제 범위 결정'))),
]
