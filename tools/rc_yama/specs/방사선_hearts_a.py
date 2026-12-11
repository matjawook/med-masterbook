# Radiology RC yama heart counts, weeks 1-6 (brief_rad_a)
def h(sec, a, n, cell=None, nth=None):
    d = dict(sec=sec, a=a, n=n)
    if cell: d['cell'] = cell
    if nth is not None: d['nth'] = nth
    return d

HEARTS = [
    # w1-1
    h('w1-1', '인류학적기준선', 3), h('w1-1', '안각이공선', 2), h('w1-1', '안와이공선', 2, nth=0),
    h('w1-1', 'Chamberlain선', 3), h('w1-1', 'McGregor / Digastric', 2), h('w1-1', 'Basal angle', 1, nth=2),
    h('w1-1', 'Caldwell (PA', 3), h('w1-1', 'Lateral projection', 3), h('w1-1', "Towne's projection", 3, nth=0),
    h('w1-1', 'Axial (basal) projection', 1), h('w1-1', 'Transorbital projection', 3),
    h('w1-1', '내이도 가장 잘 보임', 1), h('w1-1', "Water's view", 2),
    # w1-2
    h('w1-2', 'pineal gland', 2), h('w1-2', 'choroid plexus', 2), h('w1-2', 'dura', 2),
    h('w1-2', '치상핵(dentate nucleus)', 2), h('w1-2', '뇌피질(GM, 32', 2), h('w1-2', '뇌백질(WM, 25', 2),
    h('w1-2', '뇌척수액(CSF) > 물', 2), h('w1-2', '지방(-50', 2), h('w1-2', '정상 뇌구조 CT 음영', 2),
    h('w1-2', 'Blood – Cistern', 1),
    h('w1-2', 'Circummesencephalic', 2), h('w1-2', 'Suprasellar cistern', 2), h('w1-2', 'Willis circle', 2),
    h('w1-2', 'Quadrigeminal cistern', 2), h('w1-2', 'Sylvian cistern', 2),
    # w2-1
    h('w2-1', 'T2WI (long TR', 3), h('w2-1', '지방 < 뇌백질(WM) < 뇌피질(GM) < 뇌척수액(CSF)', 2),
    h('w2-1', '지방 > 뇌백질(WM) > 뇌피질(GM) > 뇌척수액(CSF)', 2),
    h('w2-1', 'PDI (양자농도영상)', 2), h('w2-1', '지방 > 뇌피질(GM) > 뇌백질(WM)', 2),
    # w2-2
    h('w2-2', 'DWI (확산강조영상)', 3), h('w2-2', 'Perfusion MRI (관류영상)', 3), h('w2-2', 'fMRI (기능적 MRI)', 3),
    h('w2-2', '신경활동 항진', 2), h('w2-2', 'MRS (자기공명분광법)', 3),
    h('w2-2', '1927 Egas Moniz', 1), h('w2-2', 'Seldinger 경피적 도자술', 1), h('w2-2', '합병증 0.16% 보고', 2),
    h('w2-2', 'ACA (전대뇌동맥)', 3), h('w2-2', 'MCA (중대뇌동맥)', 3), h('w2-2', 'PCA (후대뇌동맥)', 3),
    h('w2-2', 'Anterior choroidal a.', 3), h('w2-2', '측두엽 일부', 2),
    # w3-1
    h('w3-1', '봉합선 분리', 1), h('w3-1', '두개 확장', 1), h('w3-1', 'convolutional marking 증가', 1),
    h('w3-1', '터어키안(sella turcica) 변화 현저', 1),
    h('w3-1', 'Empty sella / pituitary fossa', 2), h('w3-1', 'Optic nerve sheath widening', 2),
    h('w3-1', 'Distension of the peri-optic', 2), h('w3-1', 'Optic nerves tortuosity', 2), h('w3-1', 'Narrowed right transverse sinus', 2),
    h('w3-1', 'Meningocele / Encephalocele', 1), h('w3-1', 'Epidermoid / Dermoid', 1), h('w3-1', 'Histiocytosis X', 1),
    h('w3-1', 'Hemangioma', 1), h('w3-1', '전이암 · 형질세포종', 1),
    h('w3-1', 'Linear calcification', 2), h('w3-1', 'Astrocytoma(성상세포종)', 2), h('w3-1', 'Curvilinear calcification', 2),
    h('w3-1', 'AVM', 2, nth=0), h('w3-1', 'Tramline calcification', 2), h('w3-1', 'Sturge-Weber syndrome', 2),
    h('w3-1', 'Soap-bubble calcification', 2), h('w3-1', 'Paragonimiasis', 2), h('w3-1', 'Cottonwool calcification', 2),
    # w3-2
    h('w3-2', 'EDH (경막외출혈)', 2), h('w3-2', 'SDH (경막하출혈)', 2), h('w3-2', 'SAH (지주막하출혈', 3),
    h('w3-2', '외상성 뇌실질 출혈', 2), h('w3-2', 'DAI (미만성', 2),
    h('w3-2', '기저핵(80%', 3), h('w3-2', '뇌교(10%)', 3), h('w3-2', '소뇌(특히', 3), h('w3-2', '치상핵)', 3),
    # w5-1
    h('w5-1', '연기 모양(puff of smoke)', 1), h('w5-1', 'AVM (뇌동정맥기형)', 3), h('w5-1', '증상 유발 혈관기형 중 최다', 3),
    h('w5-1', 'CVM (해면상 정맥기형)', 3), h('w5-1', 'MRI에서 가장 빈번한 혈관기형', 3), h('w5-1', '혈관촬영(DSA) 정상', 3),
    h('w5-1', '다양한 stage blood clots', 3), h('w5-1', 'Venous malformation(정맥기형)', 1),
    h('w5-1', '뇌동맥류 (p.194', 3), h('w5-1', '40~60대 고혈압', 3), h('w5-1', 'SAH 발현', 3), h('w5-1', '호발', 3),
    # w6-1
    h('w6-1', '성상세포종 (Astrocytoma)', 3), h('w6-1', 'GBM (교모세포종', 3), h('w6-1', '가장 흔한 원발성 악성 뇌종양', 1),
    h('w6-1', '핍돌기교종 (Oligodendroglioma', 3), h('w6-1', '20~40대', 2), h('w6-1', '뇌종양 5%', 2),
    h('w6-1', '90% 커다란 결절성', 1), h('w6-1', '대뇌반구(전두엽', 2), h('w6-1', '분화가 안 될수록', 2),
    h('w6-1', '상의세포종 (Ependymoma', 2), h('w6-1', '맥락총유두종 (p.222)', 3), h('w6-1', '수아종 (Medulloblastoma', 5),
    # w6-2
    h('w6-2', '림프암 (Lymphoma', 3), h('w6-2', '수막종 (Meningioma', 2), h('w6-2', '가장 흔한 축외', 2), h('w6-2', '중년 여성(45세', 2),
    h('w6-2', 'falx·대뇌궁융부', 2), h('w6-2', '경계 명확·균질 조영증강', 2), h('w6-2', '신경초종 (Schwannoma', 2),
    h('w6-2', '뇌낭미충증 (Neurocysticercosis', 3), h('w6-2', 'Taenia solium', 2), h('w6-2', '혈행성 CNS 낭포 형성', 2),
    h('w6-2', '초기(생존 유충)', 3), h('w6-2', '1 cm 다발성 낭포', 3), h('w6-2', '유충 사멸(degeneration)', 2),
    h('w6-2', '후기', 2, nth=1), h('w6-2', '다양한 stage 병변 공존', 2),
]
