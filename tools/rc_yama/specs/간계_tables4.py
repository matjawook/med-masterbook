# 간계내과학: 남은 줄글·나열 칸 → 하위표 (2026-12-10, 사용자 요청)
EDITS = [
dict(sec='sec-m1', a='•♥♥저농도(20%미만):위선을', op='sub', new=[
    ('♥♥ 저농도(20% 미만)', '<strong>위선 자극 → 위액 분비 증가!</strong>'),
    ('♥♥ 고농도(20% 이상)', '<strong>위액 분비 감소 · 점액 분비 증가!</strong>'),
    ('과음·상습', '심한 고농도 과음 시 위점막 울혈·출혈·위염, 상습 음주 시 위궤양·췌장염↑'),
]),
dict(sec='sec-m1', a='•“CYP2E1은알코올농도가낮을때', op='sub', new=[
    ('<s>CYP2E1은 농도가 낮을 때 활성화</s>', '<strong>X (높을 때!)</strong>'),
    ('<s>Catalase가 대사의 약 90%</s>', '<strong>X (ADH가 90%, Catalase는 미미!)</strong>'),
]),
dict(sec='sec-m1', a='•Ethanol(에탄올)→[ADH/MEOS]', op='sub', new=[
    ('<code>Ethanol</code>', '→ [ADH / MEOS] →'),
    ('<strong>Acetaldehyde</strong> (중간산물)', '<strong>독성물질 — 숙취·간손상 유발!</strong> → [ALDH] →'),
    ('<strong>♥♥♥Acetate</strong> (최종산물)', '<strong>무독성!</strong>'),
]),
dict(sec='sec-m2', a='①비장종대(→♥♥비기능항진증', op='sub', new=[
    ('① 비장종대', '♥♥비기능항진 → 적혈구·백혈구·혈소판 감소!'),
    ('② ♥♥♥식도정맥류', '파열 시 대량출혈 · 박궐증'),
    ('③ ♥복부정맥노창', '배꼽 중심 메두사머리(caput medusae)'),
    ('④ 치핵 · ⑤ ♥복수 · ⑥ 족부종', '의식장애 · 간성구취 동반'),
]),
dict(sec='sec-m2', a='♥♥♥♥♥♥고단백질,고비타민식이/', op='sub', new=[
    ('♥♥♥♥♥♥ 기본', '<strong>고단백질 · 고비타민</strong> (콩류·육류·어류 단백질 + 신선한 채소)'),
    ('체중감소 시', '<strong>고열량 · 고당질</strong>'),
    ('♥♥♥♥ 지방', '<strong>열량의 25% 이하로 제한</strong> → 간 부담↓'),
    ('주의', '날로 먹는 생식은 간 부담으로 비권장'),
]),
dict(sec='sec-m3', a='한의학肝厥證(간궐증)범주', op='sub', new=[
    ('한의 범주', '<strong>肝厥證(간궐증)</strong>'),
    ('기전', '간기능부전 + 문맥전신단락(portosystemic shunt) → 독성물질 뇌 유입 → 의식장애 · 신경근육 활성도 항진'),
    ('급성', '전격성간염 등 — 치명적(75%↑ 사망)'),
    ('♥ 만성', '<strong>간경변의 만성 간성뇌병증은 가역적(유발인자 제거 시 회복)!</strong>'),
]),
dict(sec='sec-m3', a='의식혼란명확(섬망·성격변화', op='sub', new=[
    ('의식', '의식혼란 명확 — 섬망·성격변화·지능황폐화, 시간/장소/사람 지남력 장애'),
    ('♥♥ 신경 소견', '<strong>날개치기 진전(flapping tremor, asterixis)</strong> — 팔 뻗고 손목 배굴 시 새 날개 치듯 규칙적 떨림'),
    ('뇌파', '<strong>삼상파(triphasic wave)</strong> (100% 발견되진 않음)'),
]),
dict(sec='sec-m5', a='•한국간농양의대부분차지', op='sub', new=[
    ('위상', '한국 간농양의 대부분 (한의학 <strong>肝癰(간옹)</strong>)'),
    ('원인균', '<strong>폐렴막대균(Klebsiella) 78% 최다</strong> · ♥대장균 10% · ♥♥포도상구균 7.8% · 연쇄상구균 5%'),
]),
dict(sec='sec-m5', a='•주증상:우상복부동통,오한·발열', op='sub', new=[
    ('주증상', '<strong>우상복부 동통 · 오한·발열(39~40℃ 이장열/간헐열) · 황달 · WBC↑</strong> · 권태 · 오심·구토'),
    ('진단', '초음파(우엽 두꺼운 벽 저에코) · CT(농양벽 조영증강) · <strong>혈액/농양 세균배양</strong>'),
    ('치료', '<strong>경피적 배농술 + 항생제</strong> (심하면 절제)'),
]),
dict(sec='sec-m5', a='•진단:대변검사(충란확인)', op='sub', new=[
    ('진단', '<strong>대변검사(충란)</strong> · 혈청 항체'),
    ('♥ 예방', '<strong>민물고기 생식(회) 금지</strong>'),
    ('♥ 치료', '<strong>Praziquantel</strong> 특효'),
]),
dict(sec='sec-m5', a='•진단:Treponema항원검사법', op='sub', new=[
    ('진단', '<strong>Treponema 항원 검사</strong>'),
    ('치료', '<strong>구매요법(驅梅療法)</strong> — 양매창 치료, <strong>양매일제산(楊梅一劑散)</strong>'),
]),
dict(sec='sec-m5', a='♥heme합성과정에관여하는효소의', op='sub', new=[
    ('♥ 원인', '<strong>heme 합성 효소 장애</strong>'),
    ('① 간성', '복통 · 신경증상 · 정신장애'),
    ('② 적혈구조혈성', '피부 광과민반응'),
    ('<strong>★함정</strong>', '<strong>21-중30: α1-AT 결핍증과 정의를 바꿔치기한 오답 선지!</strong>'),
]),
dict(sec='sec-m6', a='①담석에의한담낭내의강한에코', op='sub', new=[
    ('①', '담낭 내 <strong>강한 에코(고에코)</strong>'),
    ('②', '그 뒤 <strong>후방음향음영(posterior acoustic shadowing)</strong>'),
    ('③ ♥', '<strong>체위 변화에 따라 에코 이동!</strong> (가득 차면 Shell sign) <strong>[19-중38 정답 ③!]</strong>'),
]),
dict(sec='sec-m6', a='①♥담낭내에저에코성(hypoechoic)', op='sub', new=[
    ('① ♥', '<strong>담낭 내 저에코성(hypoechoic) 융기성 종괴</strong>'),
    ('② ♥', '<strong>담낭벽 일부·전체 융기와 부정연한 비후</strong>'),
    ('③ ♥', '대부분 결석 동반하나 종괴는 <strong>저에코 · 후방음영 없음!</strong> <strong>[19-중36 정답 ①, ②!]</strong>'),
]),
dict(sec='sec-m6', a='②♥寒熱(한열)형:(발열·미열에해당)', op='set', new=
    '② ♥<strong>寒熱(한열)형</strong>' + SUB(
    ('증상', '(발열·미열) 구고 · 식소 · 한열왕래 · 오한발열 등 염증반응 두드러짐'),
    ('치법', '<strong>淸熱解毒(청열해독) 疏肝和解(소간화해)</strong>'),
    ('처방', '♥<strong>消癰解毒湯(소옹해독탕) + 小柴胡湯(소시호탕)</strong> <strong>[19-중39 정답 ③!]</strong>'))),
dict(sec='sec-m6', a='•초반부터♥♥폐쇄성황달과', op='sub', new=[
    ('♥♥ 흔한 증상', '<strong>초반부터 폐쇄성 황달 → 심한 소양감</strong>'),
    ('징후', '<strong>Courvoisier 징후(무통성 담낭 촉지)</strong> · 동통 경함 · 지방설사 · 체중감소'),
    ('♥♥ 검사', '<strong>AFP는 증가하지 않는다!</strong>'),
]),
dict(sec='sec-m6', a='•♥♥대부분잘진단이되지않아발견시', op='sub', new=[
    ('♥♥ 발견', '<strong>대부분 진단이 늦어 발견 시 수술 불가(70% 근치술 불가)</strong>'),
    ('♥ 비교', '<strong>담관암보다 예후 나쁨</strong> (평균 생존 4~5개월)'),
    ('♥♥ 수치', '<strong>1년 내 사망률 95% · 5년 생존율 5% 미만!</strong>'),
]),
dict(sec='sec-m6', a='•초반황달로담낭암보다발견이빨라', op='sub', new=[
    ('발견', '초반 황달로 담낭암보다 빨리 발견 → 예후 비교적 좋음'),
    ('♥♥ 이유', '<strong>종양이 서서히 자라고 전이가 늦음</strong>'),
    ('생존', '1~2년 가능, 5년 생존율 30% 미만 (사인: 화농성 담관염·패혈증)'),
]),
dict(sec='sec-m6', a='•원인불명자가면역에의한세균감염을', op='sub', new=[
    ('정의', '원인불명 자가면역, <strong>세균감염 없는 지속적 간내 담즙정체</strong>'),
    ('♥♥ 병리', '<strong>간내 세담관의 만성 비화농성 파괴성 염증 · 섬유성 폐쇄</strong> (ERCP상 담관 확장 없음!)'),
]),
dict(sec='sec-m6', a='•간외담관과간내담관을침범하는', op='sub', new=[
    ('정의', '간외·간내 담관 침범 진행성·염증성·경화성·폐색성 질환 (대장 유래 문맥 독혈증·세균혈증 관련)'),
    ('♥♥ ERCP', '<strong>다발성 담관협착 · 구슬(염주알) 모양 협착!</strong>'),
]),
dict(sec='sec-m6', a='•♥♥♥♥혈청미토콘드리아항체', op='sub', new=[
    ('♥♥♥♥ 항체', '<strong>혈청 미토콘드리아 항체(IgG AMA) 90% 이상 양성!</strong>'),
    ('♥♥♥♥ 효소', '<strong>ALP↑(예: 750) · ♥GGT↑(예: 520) · IgM↑ · 콜레스테롤↑</strong> (AST/ALT 50~58로 경미!)'),
]),
dict(sec='sec-m6', a='•AMA음성(p-ANCA65%', op='sub', new=[
    ('항체', 'AMA 음성 (p-ANCA 65% 양성이나 빈도 낮음)'),
    ('효소', 'ALP 3배 이상 상승'),
    ('진단', '<strong>ERCP가 가장 좋음 (염주알 모양 협착)</strong>'),
]),
dict(sec='sec-m6', a='•제1선택약:UDCA', op='sub', new=[
    ('제1선택', '<strong>UDCA(우르소데옥시콜산)</strong> + 지용성 비타민(A·D·E·K) 주사 · 칼슘'),
    ('대증', '소양감 → 콜레스티라민 / 말기 → 간이식'),
    ('예후 지표', '<strong>혈청 빌리루빈</strong> (&lt;2 → 8~13년 생존, &gt;6 → 2년 미만)'),
]),
dict(sec='sec-m7', a='①수송기능(산소·CO2,영양물질', op='sub', new=[
    ('<strong>① 수송</strong>', '산소·CO2 · 영양물질 · 노폐물(간/신장으로) · 근육 열(체온 조절) · 호르몬'),
    ('<strong>② 보호</strong>', '면역물질 · 삼투압(300mOsm/L)·산염기평형 조절 · 혈소판·응고인자 지혈'),
]),
dict(sec='sec-m7', a='•잘사용하지않으며응급상황에서만', op='sub', new=[
    ('원칙', '잘 쓰지 않고 응급상황에서만'),
    ('♥ 적응', '<strong>총혈액량 25% 이상 급성출혈 → ♥체액량 보급(혈액량 확장) + 적혈구 공급(산소운반)이 동시에 시급할 때!</strong>'),
    ('예', '외상 · 수술 · 심한 위장관/자궁출혈 <strong>[19-기29 ①, 20-기22 ① 정답!]</strong>'),
]),
dict(sec='sec-m7', a='•백혈구제거혈구:백혈구항체에대한', op='sub', new=[
    ('<strong>백혈구제거혈구</strong>', '<strong>발열 등 비용혈성 수혈부작용 예방</strong> · 혈소판수혈불응증·이식편대숙주반응 예방'),
    ('<strong>세척적혈구</strong>', '생리식염수 세척으로 혈장 제거 → <strong>PNH · 혈장 단백 과민반응(알레르기 쇼크) 예방</strong>'),
]),
dict(sec='sec-m8', a='①후유증없이완전회복,②무담즙', op='sub', new=[
    ('경과', '① 후유증 없이 완전 회복'),
    ('증상', '② 무담즙 회색변 · ④ 지속적 황달·소양감 8~29주'),
    ('한방', '<strong>열울혈어</strong> (지주상혈관종·간섬유화 없음)'),
]),
dict(sec='sec-m8', a='간광범위괴사로간위축,①평소건강', op='sub', new=[
    ('병리', '간 광범위 괴사 → 간 위축'),
    ('예후', '① 평소 건강했던 사람이 사망률 더 높음(80%↑, 2~3주 내)'),
    ('증상', '③ 반복 구토 · 간성구취 · 출혈 · 간성혼수'),
    ('한방', '⑤ <strong>急黃(급황)</strong> — 열독내치, 치법 사하해독·청열해독 양혈'),
]),
# ── 기말 ──
dict(sec='sec-ch1', a='급한것부터반대순(③조직철', op='sub', new=[
    ('회복 순서', '급한 것부터(소실의 반대): <strong>③ 조직철 → ② 혈색소철·혈청철 → ① 저장철</strong>'),
    ('투여 기간', '<strong>Hb 정상화(약 2개월) 후에도 저장철 채우려 6개월 이상</strong> 유지!'),
]),
dict(sec='sec-ch1', a='음식속Fe³⁺(3가철)이위산에의해', op='sub', new=[
    ('환원', '음식 <strong>Fe³⁺</strong> → 위산 → <strong>♥Fe²⁺로 환원</strong>'),
    ('흡수', '<strong>♥십이지장·공장 상부 점막</strong> (1일 섭취 ~20mg 중 약 1mg 흡수 = 생리적 손실 ~1mg/일)'),
    ('이동', '점막 통과 후 즉시 <strong>Fe³⁺로 산화</strong> → 혈장'),
    ('흡수장애', '위산 부족 · 위/십이지장 절제'),
]),
dict(sec='sec-ch1', a='조직세포내에서♥아포페리틴', op='sub', new=[
    ('<strong>페리틴</strong>', '♥아포페리틴 + 철 → <strong>동원 가능한 저장철</strong> (헤모시데린보다 동원 빠름)'),
    ('<strong>헤모시데린</strong>', '페리틴 변성형 → <strong>고정 저장철</strong>'),
    ('♥ <strong>혈청 페리틴</strong>', '저장철이 혈청으로 소량 용출 → <strong>체내 저장철(조직철) 지표</strong>, 감소 시 IDA 시사'),
]),
dict(sec='sec-ch1', a='♥초기정상→점차소적혈구성저색소성', op='sub', new=[
    ('♥ 경과', '<strong>초기 정상 → 점차 소적혈구성 저색소성 빈혈</strong>'),
    ('♥♥♥♥ 지수', '<strong>MCV↓ · MCH↓ · MCHC↓</strong>, 적혈구 400만/mm³ 이하'),
    ('철 검사', '혈청철↓(&lt;50 μg/dL) · ♥<strong>혈청 ferritin↓(&lt;12 ng/mL)</strong> · <strong>TIBC↑(&gt;350) · UIBC↑</strong> · transferrin 포화도 <strong>15% 이하</strong> · FEP↑'),
    ('골수생검', '타 빈혈 감별 외 불필요'),
]),
dict(sec='sec-ch2', a='VitaminB₁₂또는엽산결핍→DNA', op='sub', new=[
    ('기전', '<strong>B₁₂ 또는 엽산 결핍</strong> → DNA 합성장애로 핵 미성숙 + 세포질·혈색소는 정상 → <strong>핵/세포질 불균형 · 세포 거대화(대구성 정색소성)</strong>'),
    ('한의', '<strong>血虛(혈허) · 萎黃(위황)</strong>'),
    ('PBS', '<strong>과분엽 호중구 · 망상적혈구 감소</strong>, 심하면 <strong>범혈구감소증</strong>'),
]),
dict(sec='sec-ch2', a='동물성식품(쇠고기·간·생선', op='sub', new=[
    ('섭취', '동물성 식품(쇠고기·간·생선·달걀·우유)'),
    ('①', '<strong>위산</strong>으로 B₁₂ 유리'),
    ('②', '위저부 벽세포 <strong>내인자(IF)와 결합</strong>'),
    ('③', '<strong>회장 말단 수용체</strong>에서 IF-B₁₂ 흡수'),
    ('④', '<strong>transcobalamin</strong>과 결합해 혈중 이동'),
    ('⑤', '남은 양 <strong>간에 저장</strong>'),
    ('핵심', '위산 · IF · 회장 점막 중 하나만 문제여도 결핍!'),
]),
dict(sec='sec-ch2', a='VitB₁₂결핍은피하·근육주사(경구', op='sub', new=[
    ('<strong>Vit B₁₂</strong>', '<strong>피하·근육 주사 (경구 X)</strong> — 100 μg 매일 2주 → 주 2회 4주 (흡수장애 지속 시 월 1회 평생)'),
    ('B₁₂ 주의', '엽산 단독 투여 시 신경증상 악화 가능 · 아급성 결합성 척수변성은 12~18개월 내 미회복 시 비가역'),
    ('<strong>엽산</strong>', '<strong>1~2 mg 4~5주 경구</strong> 기본 (경구 불가 시만 비경구)'),
]),
dict(sec='sec-ch2', a='정적혈구정색소성범혈구감소+혈청철', op='sub', new=[
    ('검사', '정적혈구 정색소성 범혈구감소 · 혈청철↑ · TIBC 불변 · UIBC↓ · ferritin↑ · 지방성 골수(섬유화·침윤 없음)'),
    ('중증 기준', '아래 3개 중 <strong>2개 이상</strong>'),
    ('호중구', '<strong>&lt;500/μL</strong> (&lt;200 초중증, &lt;1,000 자가격리)'),
    ('혈소판', '<strong>&lt;20,000/μL</strong>'),
    ('망상적혈구', '<strong>&lt;20,000~40,000/μL</strong> (&lt;1%)'),
]),
dict(sec='sec-ch2', a='중증40세이하동종조혈모세포이식', op='sub', new=[
    ('중증 40세 이하', '동종조혈모세포이식 (♥HLA 일치 골수이식 60~90% 성공)'),
    ('♥ 면역억제요법', '관해 60~80%, ♥이 중 1/3 재발, 20~50%는 MDS로 이행'),
    ('♥ 수혈만', '80%가 18~24개월 내 사망'),
    ('♥ 예후', '<strong>혈구수(호중구)·감염과 직결</strong>, 사망 원인 최다 = <strong>감염(세균·진균)/패혈증</strong>'),
]),
dict(sec='sec-ch3', a='♥♥Indirectbilirubin↑,♥Di', op='sub', new=[
    ('빌리루빈', '♥♥<strong>간접↑</strong> · ♥직접 정상'),
    ('효소', '♥♥♥<strong>LDH 1,2↑</strong>'),
    ('소변', '♥요중 urobilinogen↑ · 요중 bilirubin(−)'),
    ('혈청', '<strong>♥♥haptoglobin↓</strong> (유리 Hb와 결합해 소모)'),
    ('골수 반응', '♥♥<strong>망상적혈구↑↑</strong>'),
]),
dict(sec='sec-ch3', a='상염색체우성.♥선천적적혈구막골격', op='sub', new=[
    ('유전', '상염색체 우성'),
    ('♥ 기전', '적혈구막 골격단백 이상 → 구형(중심 창백 소실) → 삼투압 취약 → <strong>비장 혈관외 용혈</strong>(빈혈·황달·비장종대)'),
    ('검사', '삼투압저항 약화 · 자가용혈시험 양성(포도당 첨가로 저지)'),
    ('치료', '<strong>6세 이후 비장절제</strong> (미시행 시 파르보 B19·담석 위험 / 시행 시 세균 패혈증 주의)'),
]),
dict(sec='sec-ch3', a='복용중인약재가빈혈을일으키는지', op='sub', new=[
    ('원칙', '복용 약재가 빈혈을 일으키는지 반드시 질문'),
    ('자가항체형', 'α-methyldopa'),
    ('합텐형', 'penicillin (혈관내 용혈)'),
    ('면역복합체형', 'quinidine · sulfonamide 등'),
]),
dict(sec='sec-ch3', a='血虛(혈허)·虛弱黃疸(허약황달)', op='sub', new=[
    ('범주', '<strong>血虛(혈허) · 虛弱黃疸(허약황달)</strong>'),
    ('병기', '元氣(원기) 허약 + <strong>心(심: 心主血(심주혈)) · 肝(간: 肝藏血(간장혈)) · 脾(비: 脾統血(비통혈)) 三臟(삼장)</strong> 기능 저하'),
    ('급성 용혈', '<strong>凉血淸血(량혈청혈) · 淸熱解毒(청열해독)</strong>'),
    ('만성 용혈', '<strong>溫化寒濕(온화한습) · 補益氣血(보익기혈)</strong>'),
    ('발증(crisis)', '<strong>滋陰(자음) · 凉血淸血(량혈청혈)</strong>'),
]),
dict(sec='sec-ch4', a='♥♥♥원인불명의만성질환(원발성)이자', op='sub', new=[
    ('♥♥♥ 정의', '<strong>원인불명 만성(원발성) 골수증식성 질환</strong>'),
    ('♥♥ 호발', '<strong>60대 이후 중·노년 남성</strong>'),
    ('기전', '조혈모세포 <strong>EPO 감수성 과도↑</strong> → 소량 EPO에도 적혈구 과다 증식 (<strong>음성 되먹임으로 혈·요중 EPO↓!</strong>)'),
    ('동반', '백혈구·혈소판 증가(범혈구 증가) · <strong>LAP score↑</strong>'),
    ('♥♥♥ 결과', '<strong>혈액 점조도↑ → 혈류 정체 → 혈전(CVA 등)</strong>, 조절 안 되면 아스피린'),
]),
dict(sec='sec-ch5', a='22번장완이9번으로전위(bcr/abl', op='sub', new=[
    ('기전', '22번 장완 → 9번 전위 (BCR-ABL1 융합 → tyrosine kinase 활성)'),
    ('<strong>CML</strong>', '<strong>95% 양성</strong> (관해 후에도 유지, <strong>음성이면 오히려 예후 불량!</strong>)'),
    ('<strong>성인 ALL</strong>', '<strong>20~30% 양성</strong> (양성이면 예후 매우 불량!)'),
    ('치료', 'CML 만성기 <strong>Imatinib(Gleevec)</strong>'),
]),
dict(sec='sec-ch5', a='조혈모세포이식은관해가아닌완치목표', op='set', new=
    '<strong>조혈모세포이식은 관해가 아닌 완치 목표!</strong>' + SUB(
    ('AML 예후 6대 요인', '♥① 연령 · ② 이차성 백혈병 여부 · ③ 백혈구 수 · ④ FAB 아형 · ⑤ ♥염색체·유전자 소견 · ⑥ 관해유도 후 호전속도'))),
dict(sec='sec-ch6', a='골수에서B세포가분화한♥비정상형질세포', op='sub', new=[
    ('정의', '골수 B세포 유래 <strong>♥비정상 형질세포</strong>의 단클론성 악성 증식'),
    ('분비', '비정상 면역글로불린(<strong>M단백</strong>) · 파골세포 활성화 인자(OAF) · IL-6'),
    ('역학', '♥<strong>원발성 악성 골종양 최다(45%)</strong>, 평균 진단 68세, 40세 이하 드묾'),
]),
dict(sec='sec-ch6', a='빈혈(정상조혈억제),감염증가', op='sub', new=[
    ('빈혈 · 감염', '정상조혈 억제 · 정상 Ig↓'),
    ('압박골절', '♥♥등·허리 통증, 90% X-ray 이상'),
    ('♥♥ 대사', '<strong>고칼슘혈증 · M단백 상승</strong>'),
    ('♥ 신장장애', '<strong>Bence-Jones protein</strong>이 사구체 통과 → 세뇨관 침착·폐색'),
    ('과다점도증후군', 'M단백↑ → 두통·현기·심부전·망막정맥 팽창·혈소판 부착 출혈'),
]),
dict(sec='sec-ch6', a='♥약10%수년간느린경과(경과관찰)', op='sub', new=[
    ('♥ 느린 경과', '약 10% 수년간 — 경과관찰 (♥치료 어려움: 이식·항암 비시행)'),
    ('진행기', '<strong>MP요법(melphalan + prednisolone)</strong> 등 복합항암 · 인터페론 · 조혈모세포이식'),
    ('방사선', '완치 불가, 뼈 통증·골절 예방 보조'),
    ('예후', '<strong>치료는 잘 되나 완치 드묾</strong> (평균 생존 ~3년, 내성 흔함)'),
]),
dict(sec='sec-ch7', a='•골수증식종양(MPN)에포함', op='sub', new=[
    ('분류', '<strong>골수증식종양(MPN)</strong> (PV·CML·본태성혈소판증과 함께)'),
    ('원인', '일차성 <strong>JAK2 · MPL</strong> 변이 / 이차성 혈액질환·감염·자가면역'),
    ('증상·진단', '빈혈·감염 + 골수외 조혈로 <strong>간비종대</strong>, 도말 <strong>눈물방울 적혈구</strong>!'),
    ('치료', '무증상·저위험 추적관찰 · 젊으면 조혈모세포이식 · 중등도~고위험 <strong>JAK2 억제제(Ruxolitinib)</strong>'),
]),
dict(sec='sec-ch7', a='•조혈모세포형태·기능이상→초기', op='sub', new=[
    ('경과', '조혈모세포 형태·기능 이상 → <strong>범혈구감소</strong>, 10~40% <strong>AML</strong>로 이행 (모세포 <strong>≥20%</strong> = 급성백혈병)'),
    ('예후 양호', '불응성 철아구성 빈혈형 · <strong>5q-</strong>'),
    ('예후 불량', '<strong>단일 -7</strong>'),
    ('치료', '저위험 보존·면역억제·조혈성장인자 / 고위험 <strong>동종 조혈모세포이식</strong>(유일한 완치)'),
]),
dict(sec='sec-ch7', a='①Bernard-Soulier증후군:부착장애', op='sub', new=[
    ('① <strong>Bernard-Soulier</strong>', '부착 장애'),
    ('② <strong>Glanzmann 혈소판무력증</strong>', '응집 장애'),
    ('③ <strong>저장풀질환</strong>', '방출 장애'),
    ('④ <strong>Wiskott-Aldrich</strong>', '선천성 면역결핍 동반'),
    ('후천성', '아스피린 · 항히스타민제 · 항생제 · 알코올 · 스테로이드 · 요독증'),
]),
dict(sec='sec-ch7', a='•혈소판감소성자반증:수명감소', op='sub', new=[
    ('<strong>혈소판감소성</strong>', '수명 감소(ITP·약물성·DIC) / 형성 부전(재생불량·백혈병·방사선)'),
    ('<strong>비혈소판감소성</strong>', '알레르기성 자반증(HSP) · 혈소판 기능장애'),
    ('<strong>약물성</strong>', 'quinidine·quinine·sulfonamide·thiazide·aspirin·penicillin — 중단 시 수일 내 회복, <strong>2~3주 이상 지속 시 약물성 제외</strong>'),
]),
dict(sec='sec-ch7', a='정상혈소판15~45만/mm³', op='sub', new=[
    ('정상', '15~45만/mm³ (교과서 24~30만), 수명 1주~10일 (교과서 14~25일)'),
    ('<strong>6~9만</strong>', '가벼운 타박에도 자반'),
    ('<strong>3~6만</strong>', '점상출혈 · 자연출혈 가능'),
    ('<strong>2만 이하</strong>', '생명 위협 자연출혈'),
    ('감소 시', '혈병퇴축 저하 · 모세혈관 저항 감소'),
]),
dict(sec='sec-ch7', a='•順症(순증):반점이희소하고윤택한', op='sub', new=[
    ('<strong>順症(순증)</strong>', '반점 희소·윤택한 홍색, <strong>흉복 → 사지</strong>로 파급하며 경감 (정기 미쇠)'),
    ('<strong>逆症(역증)</strong>', '반점 조밀·심홍자흑색, <strong>사지 → 흉복</strong>으로 파급 (정기 부족)'),
    ('참고', '두개내출혈 예방 위해 Plt &lt;2만 시 혈소판 수혈 고려'),
]),
dict(sec='sec-ch7', a='Henoch-Schönleinpurpura(', op='sub', new=[
    ('역학', '소아 <strong>2~8세 남아(3:2)</strong>, 30~50% 상기도감염 선행'),
    ('본질', '<strong>소혈관 면역복합체 혈관염</strong> — 혈액과 무관'),
    ('♥ 검사', '<strong>지혈·응고검사(혈소판·BT·PT·aPTT) 모두 정상!</strong> · 반수 이상 <strong>IgA↑</strong> · <strong>제13인자↓</strong> 가능'),
]),
dict(sec='sec-ch7', a='•♥혈우병A(제8인자)·B(제9인자)', op='sub', new=[
    ('♥ <strong>A</strong> (제8인자)', '80~85%, ♥반성열성(X-linked) — A : B = <strong>5 : 1</strong>'),
    ('<strong>B</strong> (제9인자)', '~15%, X-반성 열성'),
    ('<strong>C</strong> (제11인자)', '&lt;5%, 상염색체 불완전 열성'),
    ('발현', '<strong>여자 보인자 · 남자 발현</strong>, 임상·예후 차이 없음'),
]),
dict(sec='sec-ch7', a='•♥관절강내출혈시예후불량·♥출혈시간', op='sub', new=[
    ('♥ 혈관절증', '<strong>膝(슬) → 肘(주) → 足(족) → 肩(견) → 腕(완) → 股(고)</strong> 순, <strong>♥관절강 내 출혈 시 예후 불량</strong>'),
    ('♥ 검사', '<strong>출혈시간·혈소판 수·기능·PT·혈병퇴축·섬유소용해 모두 정상 / aPTT만 연장</strong>'),
    ('한방', '衄衊(뉵멸) · 肌衄(기뉵)'),
]),
dict(sec='sec-ch7', a='•Ehlers-Danlos:콜라겐결함', op='sub', new=[
    ('<strong>Ehlers-Danlos</strong>', '콜라겐 결함 → 관절 과도이완·탈골·혈관 취약'),
    ('<strong>Marfan</strong>', '심혈관·눈·골격 이상 (큰 키, 긴 팔·하체)'),
    ('<strong>불완전골형성</strong>', '골강도 약화 → 쉽게 골절'),
    ('<strong>괴혈병</strong> (Vit C 결핍)', '콜라겐 합성 장애 → 혈관벽 취약 · 혈소판 부착↓'),
]),
dict(sec='sec-ch7', a='•필수전제:질환이아닌병태이며', op='sub', new=[
    ('필수 전제', '질환이 아닌 병태 — <strong>♥기저질환 수반 · ♥이차적 섬유소용해 · ♥장기증상 + 출혈증상</strong> (감염·패혈증, AML/APL, 산과질환, 대수술·화상·외상)'),
    ('기전', '<strong>응고와 섬유소용해 동시 항진</strong> → 미세혈전 + 출혈'),
    ('① 혈소판', '<strong>감소</strong>'),
    ('② 응고시간', '<strong>BT · aPTT · PT · TT 모두 연장</strong>'),
    ('③ AT-III', '<strong>감소</strong>'),
    ('④ FDP · Fibrinogen', '<strong>FDP↑ · Fibrinogen↓</strong>'),
    ('⑤ 도말 · ESR', '<strong>분열적혈구(schistocyte)</strong> · <strong>ESR 지연(감소)</strong>'),
]),
dict(sec='sec-ch7', a='•서양의학:기저질환치료가최우선', op='sub', new=[
    ('<strong>양방</strong>', '<strong>기저질환 치료 최우선</strong> · 응고 우위 Heparin(출혈 금기) · 용해 우위 농축혈소판·FFP'),
    ('한방 초기', '血熱成瘀(혈열성어) → 淸熱凉血(청열량혈) · 活血化瘀(활혈화어)'),
    ('한방 후기', '血隨氣脫(혈수기탈) → 益氣攝血(익기섭혈: 益胃升陽湯(익위승양탕)) · 行氣止血(행기지혈: 莎芎散(사궁산)) · 淸血凉血止血(청혈량혈지혈: 犀角地黃湯(서각지황탕))'),
    ('<strong>지혈 한약물</strong>', '탄닌: 地楡(지유)·側柏葉(측백엽)·蓮房(연방)·蒲黃(포황)·大薊·小薊(대계·소계)·仙鶴草(선학초) / 牡蠣(모려)·烏賊骨(오적골)·龍骨(용골)·赤石脂(적석지)·花蘂石(화예석)·伏龍肝(복룡간)·烏貝散(오패산)'),
]),
]
