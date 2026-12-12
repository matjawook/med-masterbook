# 신경정신과학 RC야마(9-14주차) merge — content edits (direct HTML replace) + heart counts (hearts_apply HEARTS)
# usage: python -X utf8 tools/rc_yama/specs/신경정신과학_rc_merge.py <html>   (content REPL)
#        python -X utf8 tools/rc_yama/hearts_apply.py <html> tools/rc_yama/specs/신경정신과학_rc_merge.py  (HEARTS)
H = lambda n: '<span class="rc-h">' + '♥' * n + '</span>'

REPL = [
# ch1 귀비탕·소요산 임상연구 (yama 연구 목록 반영)
('<li><strong><span class="rc-h">♥</span> 귀비탕·소요산 임상연구</strong>: <strong>귀비탕</strong>(불면증·우울증·수술 후 섬망·관상동맥질환·만성피로증후군 연구 / <em>에이즈 환자는 한약 전반 연구</em>) · <strong>소요산</strong>(불면·중풍 후 우울증·기능성 소화불량증·알코올성 지방간·과민성장증후군·폐경기 증후군 RCT·메타분석 / <em>치매는 병용 현황 연구만 제시, RCT 근거 없음</em>).</li>',
 '<li><strong>' + H(1) + ' 귀비탕·소요산 임상연구</strong>: <strong>귀비탕</strong>(' + H(1) + ' 불면증 메타분석 프로토콜 · ' + H(1) + ' 우울증 메타분석[9 RCT, 620명] · ' + H(1) + ' 관상동맥질환 메타분석 프로토콜 · ' + H(1) + ' 중환자실 수술 후 섬망 최신 연구 · 만성피로증후군 / ' + H(1) + ' <em>항바이러스치료 중 에이즈 환자 불완전 면역재구성은 한약 전반 연구</em>) · <strong>소요산</strong>(' + H(1) + ' 중풍 후 우울증 메타분석 · ' + H(1) + ' 기능성 소화불량 가미소요산 RCT · ' + H(1) + ' 알코올성 지방간 RCT · ' + H(1) + ' 과민성장증후군 메타분석 · 불면·폐경기 증후군) · ' + H(1) + ' <strong>치매</strong>: 한약+병용 양약 사용 현황 연구만 있음(RCT 근거 없음) — 대만 치매환자 40% 이상 중의학 사용, 진단 후 ~3년 가미소요산·감맥대조탕·반하백출천마탕, 3년 이후 산조인탕·귀비탕·가미소요산·온담탕(불안·수면 개선), 벤조디아제핀 병용 많음.</li>'),
# ch2 자가관리 소화불량
('<td class="sub-v">천천히 오래 씹기 · 식후 가벼운 산책 ○ (<strong>섭식장애 동반 시 먹기명상 주의 ✕</strong>)</td>',
 '<td class="sub-v">' + H(1) + ' 규칙적인 식사시간 · 천천히 오래 씹기 · ' + H(1) + ' 식후 가벼운 산책 ○ · ' + H(1) + ' 소화불량엔 먹기명상 (<strong>섭식장애 동반 시 먹기명상 주의 ✕</strong>)</td>'),
# ch2 MBSR 유래
('<td class="sub-v">먹기명상 · 걷기명상 · 바디스캔 · 호흡명상 · 정좌명상 · 하타요가</td>',
 '<td class="sub-v">먹기명상 · 걷기명상 · 바디스캔 · 호흡명상 · 정좌명상 · 하타요가<br/>' + H(1) + ' 마음챙김은 \'알아차림\' — 인도 불교 수행(집중명상[사마타]·통찰명상[위빠사나])에서 유래, 존 카밧진(Jon Kabat-Zinn)이 1980~90년대 미국에서 질병 치료용 의료명상 8주 MBSR로 개발(요가 자세 포함)</td>'),
# ch4 지지정신요법
('<td class="sub-v"><span class="red">병 말고도 나라는 인간에 관심 + 치료자가 인간적으로 좋아해 도와주려는 마음</span></td>',
 '<td class="sub-v">' + H(1) + ' 의사(치료자)·환자 관계가 핵심 — <span class="red">' + H(1) + ' 병 말고도 나라는 인간에 관심을 갖는 사람으로 신뢰 + 치료자가 인간적으로 좋아해 도와주려는 마음</span> → ' + H(1) + ' 약해진 자아를 지지해 현실생활과 파생 문제를 더 잘 견디게 함</td>'),
('<strong><span class="rc-h">♥</span> 단기응급처치 · 감당 못 할 심한 불안 엄습 시</strong>',
 '<strong>' + H(4) + ' 단기응급처치 · ' + H(3) + ' 철저한 정신치료 도중 감당 못 할 심한 불안 엄습 시</strong>'),
('<td class="sub-v">안심(reassurance) · 지지(support) · <strong><span class="rc-h">♥</span> 환기(ventilation: 신상문제 의논)</strong> · <strong>제반응(abreaction: 억압 기억 회상+감정 분출)</strong> · 설득 · 암시(전환신경증 초기 유효)</td>',
 '<td class="sub-v">' + H(1) + ' 안심(reassurance) · ' + H(1) + ' 지지(support) · <strong>' + H(2) + ' 환기(ventilation: 신상문제 의논)</strong> · <strong>' + H(1) + ' 제반응(abreaction: 억압 기억 회상+감정 분출)</strong> · 설득 · ' + H(1) + ' 암시(어린이·덜 지적인 사람·미숙/히스테리 성격, 사고 후 불안, 뿌리 얕은 최근 전환신경증에 유효)</td>'),
# ch4 행동요법 기원: yama ♥는 Eysenck
('<td class="sub-v"><span class="rc-h">♥</span> <strong>1958 Wolpe 역제지 고안</strong> (1960 Eysenck 『행동요법과 신경증』)</td>',
 '<td class="sub-v"><strong>1958 Wolpe 역제지 고안</strong> → ' + H(3) + ' <strong>1960 영국 H. J. Eysenck 편저 『행동요법과 신경증』 출판 후 명칭 보편화</strong></td>'),
# ch4 과긴장 대처 4항
('<tr><td><strong>공포·과긴장 대처</strong></td><td><strong>착지기법(Grounding</strong>: 물건 3가지·의자/바닥 감각), 노출(<strong>경자평지</strong>, 해리/자타해 위험 시 의뢰), 의료인 자기조절 <strong>1분 STOP</strong>(Stop–Take a breath–Observe–Proceed).</td></tr>',
 '<tr><td><strong>공포·과긴장 대처</strong></td><td><strong>착지기법(Grounding</strong>: 물건 3가지·의자/바닥 감각), 노출(<strong>경자평지</strong>, 해리/자타해 위험 시 의뢰), 의료인 자기조절 <strong>1분 STOP</strong>(Stop–Take a breath–Observe–Proceed).</td></tr>'
 '<tr><td><strong>과긴장·불안 자가 대처</strong></td><td class="has-sub-tbl"><table class="sub-tbl"><tbody>'
 '<tr><th class="sub-k">호흡법</th><td class="sub-v">' + H(1) + ' 내쉬는 숨을 길게 해 교감신경 안정</td></tr>'
 '<tr><th class="sub-k">생각 조절</th><td class="sub-v">어떤 걱정인지 파악하고 ' + H(1) + ' 걱정이 타당한지 주위 사람과 대화하거나 직접 적어 확인</td></tr>'
 '<tr><th class="sub-k">신체 활동</th><td class="sub-v">족욕·반신욕 등 — 가족·지인과 함께하면 자율신경 안정에 더 도움</td></tr>'
 '<tr><th class="sub-k">마음챙김하기</th><td class="sub-v">' + H(1) + ' 생각을 억지로 바꾸지 말고 긴장·걱정을 있는 그대로 관찰·수용(호흡이완법·마음챙김 명상)</td></tr>'
 '</tbody></table></td></tr>'),
# ch5 EFT 기본 전제
('<tr><td><strong><span class="rc-h">♥</span> 역사</strong></td>',
 '<tr><td><strong>기본 전제</strong></td><td class="has-sub-tbl"><table class="sub-tbl"><tbody>'
 '<tr><th class="sub-k">①</th><td class="sub-v">경락 기능이 망가지면 부정적 감정 → 신체화·신체증상</td></tr>'
 '<tr><th class="sub-k">②</th><td class="sub-v">부정적 사건 기억이 쌓이면 부정적 신념·태도 형성</td></tr>'
 '<tr><th class="sub-k">③</th><td class="sub-v">' + H(1) + ' 경락이 잘 소통되면 부정적 감정이 제거되고 신념·태도·행동이 바뀜 — 침을 쓰지 않는 침술(경락심리치료), 몸과 마음의 지우개</td></tr>'
 '</tbody></table></td></tr><tr><td><strong><span class="rc-h">♥</span> 역사</strong></td>'),
('<td colspan="2">부분 감소(<span class="red">"여전히 ~가 남아있지만"</span>으로 수정해 5회 이상 반복).</td>',
 '<td colspan="2">부분 감소(<span class="red">"여전히 ~가 남아있지만"</span>으로 수정해 5회 이상 반복). 해결될 때까지 반복하고, 필요 시 대체할 생각·감정으로 ' + H(2) + ' <strong>선택 확언</strong>: ' + H(1) + ' "비록 내가 ~~~하지만, 나는 OOO하는 것을 선택합니다." / "그럼에도 불구하고, 나는 나 자신을 마음속 깊이 진심으로 받아들이는 것을 선택합니다."</td>'),
('<td colspan="2"><span class="red">손등타점</span>을 7~9회 두드리며</td>',
 '<td colspan="2">' + H(2) + ' <span class="red">손등타점</span>을 두드리며 9단계, 각 단계 7~9회</td>'),
# ch6 내원 동기 + 5단계
('<td>1.<strong>이유</strong>(부작용·호전·임신·낙인·비용)',
 '<td>' + H(1) + ' 한의원 내원 동기는 약효 부족뿐 아니라 <strong>부작용 때문에 감량·중단·대체</strong>를 원하는 경우가 많음.<br/>1.' + H(1) + ' <strong>이유</strong>(부작용·호전·임신·낙인·비용)'),
('·dysarthria·혼돈) — <em>탈수', '·dysarthria·혼돈·경련) — <em>탈수'),
('<strong>독성 Red flag</strong>(심한 진전', H(1) + ' <strong>독성 Red flag</strong>(심한 진전'),
('<td class="sub-v"><strong>임신 신경관결손 RR 6.54</strong></td>',
 '<td class="sub-v">' + H(1) + ' 체중증가·진전(tremor)·GI·혈소판감소·간독성·고암모니아혈증 · <strong>임신 신경관결손 RR 6.54</strong> (' + H(1) + ' 조증에 발프로산·라모트리진도 쓰이며 둘 다 뇌전증 약 — 부작용은 간단히)</td>'),
('<strong>Zolpidem(Z-drug)</strong>: ',
 H(3) + ' <strong>Z-drug: Zolpidem·Zopiclone·Zaleplon</strong> (' + H(1) + ' BZD/Z-drug 공통: 졸림·어지럼·인지·운동기능 저하·낙상·다음날 기능저하·의존/금단). Zolpidem: '),
('<td class="sub-v"><strong>Lithium toxicity</strong></td>', '<td class="sub-v">' + H(1) + ' <strong>Lithium toxicity</strong>(조증에 장기 복용, 독성이 있어 혈액검사하며 투약)</td>'),
]

HEARTS = [
# ch1
dict(sec='sec-ch1', a='보완(Complementary)', n=1),
dict(sec='sec-ch1', a='대체(Alternative)', n=1),
dict(sec='sec-ch1', a='낙인(Stigma)', n=1),
dict(sec='sec-ch1', a='의뢰(Consulted)', n=1),
dict(sec='sec-ch1', a='문화(Culture-based)', n=1),
dict(sec='sec-ch1', a='방풍통성산·황련해독탕', n=1),
dict(sec='sec-ch1', a='온담탕·계지가용골모려탕', n=1),
dict(sec='sec-ch1', a='보혈안신탕·육군자탕', n=1),
dict(sec='sec-ch1', a='여성 내분비계·월경·갱년기', n=1),
dict(sec='sec-ch1', a='엑기스제는 가미소요산만 유통', n=1),
dict(sec='sec-ch1', a='치자는 건조 유발 주의', n=1),
# ch2
dict(sec='sec-ch2', a='성제총록(聖濟總錄) 치병지술', n=3),
dict(sec='sec-ch2', a='개지이기소고(開之以其所苦', n=2),
dict(sec='sec-ch2', a='정밀한 마음씀,', n=1),
dict(sec='sec-ch2', a='자비 측은지심·위엄·너그러움·', n=1),
dict(sec='sec-ch2', a='명리(名利)', n=1),
dict(sec='sec-ch2', a='희노(喜怒)', n=1),
dict(sec='sec-ch2', a='성색(性色)', n=1),
dict(sec='sec-ch2', a='자미(滋味)', n=1),
dict(sec='sec-ch2', a='내자어도(乃資於道)', n=3),
dict(sec='sec-ch2', a='① 이정변기요법(移精變氣)', n=1),
dict(sec='sec-ch2', a='약→강 자극 점진 습관화 ↔', n=1),
# ch3
dict(sec='sec-ch3', a='약→강 자극 점진 습관화 = 현대', n=1),
dict(sec='sec-ch3', a='슬프고 괴로운 말로', n=3),
# ch4
dict(sec='sec-ch4', a='4대 기전', n=3, nth=1),
dict(sec='sec-ch4', a='저항·전이 해석(interpretation)', n=3),
dict(sec='sec-ch4', a='계통적(체계적) 탈감작법', n=4),
dict(sec='sec-ch4', a='긴장이완훈련 →', n=1),
dict(sec='sec-ch4', a='모형화(관찰학습)', n=1),
dict(sec='sec-ch4', a='조작적 조건화(긍정', n=1),
dict(sec='sec-ch4', a='양수족(兩手足)이 무겁다', n=3),
dict(sec='sec-ch4', a='8) 놀이요법', n=1),
dict(sec='sec-ch4', a='감별 및 선행 확인', n=1),
# ch5
dict(sec='sec-ch5', a='공식 단순화·EFT 창시', n=1),
dict(sec='sec-ch5', a='비대면·그룹치료 가능', n=2),
dict(sec='sec-ch5', a='SUD(주관적 고통지수) 0~10점', n=1),
dict(sec='sec-ch5', a='준비작업(Set-up)', n=5, nth=0),
dict(sec='sec-ch5', a='손날(후계혈[後谿穴])', n=2),
dict(sec='sec-ch5', a='수용확언 3회', n=2),
dict(sec='sec-ch5', a='3. 연속두드리기(Sequence)', n=1),
dict(sec='sec-ch5', a='시야 닿지 않는 먼 곳에', n=1),
dict(sec='sec-ch5', a='눈앞까지 와도 불편함 0일 때', n=1),
dict(sec='sec-ch5', a='— 묘사 전 눈물을 쏟거나', n=1),
dict(sec='sec-ch5', a='구체 사건을 묻지 않고', n=1),
# ch6
dict(sec='sec-ch6', a='초기 오심·구토·설사(가장 흔함)', n=5),
dict(sec='sec-ch6', a='관해 후 약 6개월', n=2),
dict(sec='sec-ch6', a='SSRI 유사(성기능장애 가능)', n=3),
dict(sec='sec-ch6', a='식욕·체중 증가', n=2),
dict(sec='sec-ch6', a='성기능장애·체중증가 상대적으로 적음', n=2),
dict(sec='sec-ch6', a='5-HT/NE + 다수 수용체', n=2),
dict(sec='sec-ch6', a='SARI(Trazodone', n=1),
dict(sec='sec-ch6', a='tremor·clonus·hyperreflexia', n=1),
dict(sec='sec-ch6', a='paroxetine·venlafaxine', n=1),
dict(sec='sec-ch6', a='(빠름: 1주 vs 8주땐', n=2),
dict(sec='sec-ch6', a='졸림·피로감·기억/집중 저하·', n=2),
dict(sec='sec-ch6', a='운동실조·어눌한 말투', n=2),
dict(sec='sec-ch6', a='Risperidone/Paliperidone', n=1),
dict(sec='sec-ch6', a='수용체: D2(EPS/PRL)', n=1),
dict(sec='sec-ch6', a='Donepezil·Rivastigmine·Galantamine)', n=4),
dict(sec='sec-ch6', a='NMDA 수용체 길항제', n=3),
dict(sec='sec-ch6', a='서맥·실신·QT연장', n=1),
]

if __name__ == '__main__':
    import sys
    p = sys.argv[1]; s = open(p, encoding='utf-8').read(); bad = 0
    for o, n in REPL:
        c = s.count(o)
        if c != 1: print('FAIL x%d: %s' % (c, o[:80])); bad += 1; continue
        s = s.replace(o, n)
    print('repl', len(REPL), 'fails', bad)
    if not bad and '--dry' not in sys.argv: open(p, 'w', encoding='utf-8').write(s); print('written')
