# 심계내과학: 줄글·나열 칸 → 하위표, 🐴 mly-line은 그대로 뒤에 유지 (2026-12-10, 사용자 요청)
def M(h):
    return '<div class="mly-line"><span class="mly-tag">🐴</span> ' + h + '</div>'
EDITS = [
dict(sec='sec-ch1', a='뇌혈관의순환장애로인해국소적인신경학적결손을나타', op='set', new=
    SUB(('정의', '뇌혈관의 순환장애로 인해 국소적인 신경학적 결손을 나타내는 뇌혈관 질환을 포함하는 병증'),
        ('<strong>♥ 임상증상</strong>', '<strong>人事不省(인사불성) · 手足癱瘓(수족탄탄) · 口眼喎斜(구안와사) · 言語蹇澁(언어건삽) · 偏身痲木(편신마목)</strong> (+ 半身不遂(반신불수))'))
    + M('<strong>인사 · 수족 · 구안 · 언어 · 편신 (인수구언편)</strong> → 중풍 걸리면 인수하고 9억 폄')),
dict(sec='sec-ch5', a='음주시일시호전·β-차단제(프로프라놀롤)·알프', op='set', new=
    SUB(('특징', '음주 시 일시 호전'),
        ('양방', 'β-차단제(<strong>프로프라놀롤</strong>) · 알프라졸람'),
        ('한방', '<strong>♥ 歸脾湯(귀비탕) · 歸脾溫膽湯(귀비온담탕) · 天王補心丹(천왕보심단) · 補血安神湯(보혈안신탕)</strong>'))
    + M('<strong>본태성 (프로프라놀롤 · 알프라졸람 / 귀비탕 · 귀비온담탕 · 천왕보심단 · 보혈안신탕)</strong> → 변태는 프라모델 커비 보시면 안심함<br/><strong>자세떨림 3종 (본태 · 생리 · 노인)</strong> → 변태 노인이 생리함')),
dict(sec='sec-ch7', a='피각(Putamen·조가비핵,최다—특징자세:', op='set', new=
    SUB(('① <strong>피각 (Putamen·조가비핵)</strong>', '<strong>최다 — 특징 자세: 상지 굴곡 · ♥ 하지 신전</strong>'),
        ('②', '피질하 (엽성)'),
        ('③', '시상 (Thalamus)'),
        ('④', '교뇌 (Pons, 치명적) · 소뇌 (Cerebellum, CT로 소뇌 출혈은 확인 가능!)'))
    + M('<strong>피각 · 피질하 · 시상 · 교뇌</strong> → 피자각? 하.. 사상교수 고뇌중..')),
dict(sec='sec-ch7', a='전교통동맥(ACoA)30~35%,내경동맥/후', op='set', new=
    SUB(('호발 부위', '<strong>전교통동맥(ACoA) 30~35%</strong> · <strong>내경동맥/후교통동맥(ICA/PComA) 30~35%</strong> · <strong>중대뇌동맥(MCA) 분지부 20%</strong>'),
        ('파열', '<strong>♥ 지주막하출혈(SAH)</strong> — 벼락두통, CT에서 거미·별 모양 고음영'),
        ('CT 음성 시', '<strong>♥ 소량 SAH로 CT 음성 시 반드시 요추천자(CSF 검사) 시행</strong>'),
        ('치료', '혈관내 <strong>코일링(Coiling)</strong> vs 개두술 <strong>클리핑(Clipping)</strong>'))
    + M('<strong>지주막하출혈(SAH)</strong> → 피가 존나 많이 흘러서 다 하얌, 피파티')),
dict(sec='sec-ch8', a='발열·두통·구토·오한+♥경부강직(Neckst', op='set', new=
    SUB(('증상', '발열 · 두통 · 구토 · 오한 + <strong>♥ 경부강직(Neck stiffness) · 수막자극증상(커니그 징후)</strong>'),
        ('세균성 처치', '<strong>요추천자(L3–L4)</strong> 후 지체 없이 경험적 항생제(<strong>반코마이신 + 세프트리악손 또는 세페핌</strong>) + <strong>덱사메타손</strong>'))
    + M('<strong>수막염</strong> : 경부강직·커니그(목이랑 다리 ㅈㄹ), 세균성은 혼탁한 반코·셰프·덱사 → <strong>혼탁 방구 셰프 덱스</strong>')),
dict(sec='sec-ch8', a='♥척수후근신경절(후근신경절)에잠복해있던수두대', op='set', new=
    SUB(('기전', '<strong>♥ 척수후근신경절(후근신경절)에 잠복해 있던 수두대상포진 바이러스(VZV) 재활성화</strong>'),
        ('치료', '발진 <strong>72시간 이내 아시클로비르</strong> 투여가 핵심'),
        ('합병', '안부대상포진(V1, 실명 위험) · <strong>람세이-헌트 증후군</strong>(귀 수포 + 안면마비)'))
    + M('<strong>대상포진</strong> : 척수후근신경절·아시클로비르·램지헌트 → <strong>푸근한 클로바로 램지 헌팅함</strong>')),
dict(sec='sec-ch8', a='감염후급성상행성대칭성하지무력·이상감각·심부건', op='set', new=
    SUB(('증상', '감염 후 급성 상행성 대칭성 하지 무력 · 이상감각 · 심부건반사(DTR) 소실 · CSF 단백세포해리'),
        ('치료', '<strong>♥ 스테로이드 효과 없음(X)</strong> → <strong>♥ 혈장교환술 또는 면역글로불린(IVIG)</strong>만 유효!'),
        ('<strong>♥ CIDP</strong> (만성)', '<strong>♥ 스테로이드 반응 O</strong>, 신경생검 <strong>양파속(Onion bulb)</strong>'))
    + M('<strong>길랑-바레(GBS)</strong> : 심부건 소실·대칭성 무력·스테로이드 X·혈장교환술·면역글로불린 → <strong>기린 헬창 뿔림</strong><br/><strong>CIDP</strong> : 스테로이드 굿 · 양파')),
dict(sec='sec-ch8', a='①♥감각장애②♥방광/괄약근장애(신경원성방광)', op='set', new=
    SUB(('①', '<strong>♥ 감각장애</strong>'),
        ('②', '<strong>♥ 방광/괄약근 장애 (신경원성 방광)</strong>'),
        ('③', '<strong>♥ 안구운동장애</strong> (+ 욕창)'))
    + M('<strong>ALS</strong> : 상위 + 하위 / 감각·방광·안구 X')),
dict(sec='sec-ch8', a='공간적산재(DIS)(가돌리늄조영증강1개또는T', op='set', new=
    SUB(('<strong>공간적 산재 (DIS)</strong>', '가돌리늄 조영증강 1개 또는 T2 고신호 9개 / 천막밑 1개 / 피질곁 1개 / 뇌실주위 3개 중 3가지'),
        ('<strong>시간적 산재 (DIT)</strong>', '3개월 후 새 병터'))
    + M('<strong>맥도날드</strong> : 공간 + 시간')),
dict(sec='sec-ch9', a='벤조디아제핀:①로라제팜(LorazepamIV', op='set', new=
    '<strong>벤조디아제핀</strong>' + SUB(
        ('①', '<strong>로라제팜 (Lorazepam IV, 1선 선호, 최대 2회)</strong>'),
        ('②', '<strong>디아제팜 (Diazepam IV, 최대 2회)</strong>'),
        ('③', 'IV 불가 시 <strong>미다졸람 (Midazolam IM)</strong>'))
    + M('10분 벤또 먹은 로제 다이제 쫄라')),
dict(sec='sec-ch10', a='호중구(찾아죽임:산소의존ROS·과산화수소vs', op='set', new=
    SUB(('호중구', '찾아 죽임: 산소의존 ROS · 과산화수소 vs 비의존 리소자임 · 락토페린 등'),
        ('대식세포', '결핵 · 살모넬라 · 리스테리아 · 칸디다'),
        ('과정', '화학주성 → <strong>옵소닌화(IgG+보체)</strong> → 포식소체(Phagosome) → <strong>포식용해소체(Phagolysosome)</strong> → <strong>ROI · RNI(NO)</strong> 살균'),
        ('그람음성균', '면역용균 (IgM + 보체 + 리소자임)'))
    + M('<strong>세균 면역</strong> : 세균 업소년화(옵소닌화) 포식 R(ROI·RNI)')),
]
