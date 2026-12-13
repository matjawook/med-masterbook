"""Rewrite the 산과 아침통·산후복통 card (card-w10-afterpain) to follow the RC yama p38-41.
Run: python -X utf8 tools/rc_yama/specs/산과_achim_fix.py [--apply]"""
import sys
P = '산과_기말핵심_기출마스터북.html'
def h(n): return '<span class="rc-h">' + '♥' * n + '</span>'
def sub(rows): return '<td class="has-sub-tbl"><table class="sub-tbl"><tbody>' + ''.join(f'<tr><th class="sub-k">{k}</th><td class="sub-v">{v}</td></tr>' for k, v in rows) + '</tbody></table>'
s = open(P, encoding='utf-8').read()
i = s.index('id="card-w10-afterpain"')
a = s.index('<div class="card-body">', i) + len('<div class="card-body">')
b = s.index('<div class="table-wrap" style="margin-top:6px;"><table class="tbl">\n<thead><tr><th style="width:28%;">구분</th><th>6대 현대의학 개념</th>', a)

T1 = ('\n<div class="table-wrap"><table class="tbl">\n<thead><tr><th style="width:24%;">구분</th><th>핵심 내용 (RC야마 p.38~41)</th></tr></thead>\n<tbody>\n'
 '<tr><td><strong>정의</strong></td><td>분만 후~산욕기 주증상이 <strong>아랫배 통증</strong> = 산후복통 → 그중 <strong>어혈</strong>로 생기는 것 = <strong>兒枕痛(아침통)</strong> (兒枕(아침) = 아기가 베는 베개). 분만 직후 흔함</td></tr>\n'
 '<tr><td><strong>' + h(1) + ' 생리적 산후통 vs 치료 대상</strong></td>' + sub([
   (h(1) + '생리적', '분만 후 아랫배 <strong>경미한</strong> 진통 = <strong>자궁 복구 과정</strong>(afterpains) → 생리적, 점차 저절로 소실 → <strong>보통 처치 불필요</strong>'),
   ('치료 대상', '복통이 비교적 <strong>중하고 참기 힘들거나</strong>, 가볍지만 <strong>멎지 않아</strong> 산모 건강·자궁 회복에 영향을 줄 때'),
 ]) + '</td></tr>\n'
 '<tr><td><strong>문헌</strong></td>' + sub([
   ('證治(증치) 최초', '《金匱要略(금궤요략)·産後病脈證論(산후병맥증론)》 — 血虛內寒(혈허내한)·氣滯血瘀(기체혈어)·瘀血凝着(어혈응착) 三條(삼조)'),
   ('병후', '《諸病源候論(제병원후론)》 — 産後小腹痛候(산후소복통후)'),
   ('병명 최초', '《婦人大全良方(부인대전량방)》 — <strong>兒枕腹痛(아침복통)</strong>'),
 ]) + '</td></tr>\n'
 '<tr><td><strong>병인 · 병기</strong></td>' + sub([
   ('血虛(혈허)', '허약·분만 시 실혈·' + h(1) + '<strong>산후조리 잘못</strong> → 衝任(충임)·胞脈(포맥) 濡養(유양) 못함 → <strong>不榮則痛(불영칙통)</strong>'),
   ('血瘀(혈어)', '寒邪(한사)·肝鬱氣滯(간울기체)·오로 미배출 → 어혈이 충임·포맥 阻滯(조체) → <strong>不通則痛(불통칙통)</strong>'),
 ]) + '</td></tr>\n'
 '<tr><td><strong>' + h(2) + ' 진단 (임상증상 · 검사)</strong></td>' + sub([
   (h(2) + ' 시기', '흔히 <strong>분만 후 3~4일 이내</strong> 발생 (보통 분만 후 3일부터 호전)'),
   ('통증', '하복부 <strong>강한 간헐통</strong> 또는 <strong>은은한 지속통</strong>'),
   (h(2) + ' 발열·오로', h(2) + ' 오한발열 <strong>없음</strong> · ' + h(2) + ' 오로 양상·배출 <strong>이상 있음</strong>'),
   (h(1) + ' 촉진', '하복부 비교적 <strong>단단</strong>'),
   (h(1) + ' 검사', '실험실 검사 <strong>대부분 정상</strong> (자궁 복구 불충분 정도)'),
 ]) + '<div class="inline-mly"><span class="mly-tag">🐴</span> 병적 4일 열X 오로O 단단 정상</div></td></tr>\n'
 '<tr><td><strong>변증 · 치료원칙</strong></td><td><strong>허실 감별이 포인트</strong>(병인·복통 특징·오로 양상). 調養氣血(조양기혈)이 기본 — 補中有調(보중유조)·通中有調(통중유조): 虛(허)하면 補而調之(보이조지), 實(실)하면 通而調之(통이조지). 多虛多瘀(다허다어) 고려 → 滋膩(자니)·攻破(공파) 과도 주의</td></tr>\n'
 '<tr><td><strong>침구</strong></td>' + sub([
   ('血虛型(혈허형)', '補法(보법)+灸法(구법): 關元(관원)·氣海(기해)·膈兪(격유)·脾兪(비유)·三陰交(삼음교)·足三里(족삼리)'),
   ('血瘀型(혈어형)', '瀉法(사법)+灸法(구법): 中極(중극)·歸來(귀래)·地機(지기)·膈兪(격유)·太衝(태충)'),
 ]) + '</td></tr>\n'
 '<tr><td><strong>예후 · 예방</strong></td>' + sub([
   ('예후', '보통 분만 후 3일부터 호전, 적극 치료 시 완치 · 다분만부·임신산물 잔류 시 심하고 기간 연장(수술 가능)'),
   (h(1) + ' 호발', '<strong>경산부</strong>에 흔함 (초산부 X) · 허약 체질·외사·정서·자궁 내 積血(적혈) 관련'),
   ('관찰', '출혈 적은데 수축 불량·자궁저 상승 = 자궁강 積血(적혈) → 하복부 마사지·자궁수축제 / 치료 후에도 복통·오로 적음·복구 불량 → <strong>태반·태막 잔류</strong> 의심'),
 ]) + '</td></tr>\n'
 '</tbody></table></div>\n')

T2 = ('<div class="table-wrap" style="margin-top:6px;"><table class="tbl">\n'
 '<thead><tr><th style="width:14%;">산후복통 변증</th><th style="width:46%;">핵심 증상 · 舌脈(설맥)</th><th style="width:13%;">치법</th><th style="width:27%;">처방</th></tr></thead>\n<tbody>\n'
 '<tr style="background:var(--sub-accent-soft);">\n<td><strong>🔥 ' + h(1) + ' 血虛型(혈허형)</strong><br/>(2차 Q8 출제)</td>\n'
 + sub([('임상증상', '아랫배 <strong>은은히</strong> 아프고 촉진 시 <strong>무르며 문지르면 편안(喜按(희안))</strong>, 오로 <strong>적고 묽음</strong>, 두통·심계·<strong>대변 건조</strong>'),
        ('舌脈(설맥)', '舌淡紅(설담홍)·苔薄(태박)·脈細弱(맥세약)')]) + '</td>\n'
 '<td>補血益氣(보혈익기)</td>\n'
 '<td><span class="rx-pill">' + h(1) + '腸寧湯(장녕탕)</span> <span class="rx-pill">' + h(1) + '聖愈湯(성유탕)</span> <span class="rx-pill">十全大補湯(십전대보탕)</span> <span class="rx-pill">' + h(1) + '當歸建中湯(당귀건중탕)</span>'
 '<br/><em style="font-size:0.86em;">腸寧湯(장녕탕) = 當歸(당귀)·熟地黃(숙지황)·人蔘(인삼)·麥門冬(맥문동)·阿膠(아교)·山藥(산약)·續斷(속단)·甘草(감초)·肉桂(육계) / 當歸建中湯(당귀건중탕) = 當歸(당귀)·芍藥(작약)·飴糖(이당)·桂心(계심)·生薑(생강)·大棗(대조)·炙甘草(자감초)</em></td>\n</tr>\n'
 '<tr>\n<td><strong>' + h(1) + ' 血瘀型(혈어형)</strong></td>\n'
 + sub([(h(1) + '임상증상', '아랫배 아프고 <strong>손대기 싫어함(拒按(거안))</strong>, <strong>따뜻하게 하면 약간 감소</strong>, 오로 적고 <strong>거무스레·덩어리</strong>, 안색 푸르스름하게 흼·사지 온기 부족, 흉협 그득·통증'),
        ('舌脈(설맥)', '舌黯(설암)·苔白滑(태백활)·脈沈弦(맥침현)')]) + '</td>\n'
 '<td>活血祛瘀(활혈거어)</td>\n'
 '<td><span class="rx-pill">生化湯 加 益母草(생화탕 가 익모초)</span> <span class="rx-pill">' + h(1) + '散結定疼湯(산결정동탕)</span> <span class="rx-pill">' + h(1) + '香桂散 合 失笑散(향계산 합 실소산)</span>'
 '<br/><em style="font-size:0.86em;">散結定疼湯(산결정동탕) = 當歸(당귀)·川芎(천궁)·牧丹皮(목단피)·益母草(익모초)·黑芥穗(흑개수)·乳香(유향)·山査肉(산사육)·桃仁(도인) (기출 선지 표기 "散結定痛湯(산결정통탕)"은 오타)</em></td>\n</tr>\n'
 '</tbody>\n</table></div>\n')


TH = 'style="background:rgba(232,89,12,0.10);"'
T0 = ('\n<p class="core-head"><span class="tag tag-core">🔥핵심</span> 🧭 헷갈림 정리 — 아침통이 뭐고, 생리적 통증·다른 산후 복통과 어떻게 가르나</p>\n'
 '<div class="table-wrap"><table class="tbl" style="font-size:0.92em;">\n'
 '<thead><tr><th style="width:11%;">구분</th><th style="width:15%;">생리적 산후통<br/>(afterpains)</th><th style="width:22%;">' + h(2) + ' 아침통<br/>(치료 대상 산후복통)</th>'
 '<th style="width:18%;">감별① 産褥感染腹痛<br/>(산욕감염복통)</th><th style="width:16%;">감별② 産後傷食腹痛<br/>(산후상식복통)</th><th style="width:18%;">감별③ 産後痢疾腹痛<br/>(산후이질복통)</th></tr></thead>\n<tbody>\n'
 '<tr><td><strong>정체 · 원인</strong></td><td>자궁 <strong>복구 과정</strong>의 정상 반응</td><td>분만 후~산욕기 아랫배 통증 중 <strong>심하거나 안 멎는</strong> 것. 정의상 <strong>어혈</strong> 원인 = 兒枕痛(아침통), 변증은 <strong>血虛(혈허)·血瘀(혈어)</strong> 2형</td>'
 '<td>자궁·골반 <strong>감염</strong></td><td><strong>음식</strong>(傷食(상식) 병력)</td><td><strong>대장</strong> 감염</td></tr>\n'
 '<tr><td><strong>통증 부위 · 양상</strong></td><td>아랫배 <strong>경미</strong>, 점차 저절로 소실</td><td><strong>하복부</strong> 강한 간헐통 또는 은은한 지속통</td>'
 '<td>복통이 <strong>줄지 않고</strong> 손대지 못하게 함(拒按(거안))</td><td><strong>胃脘部(위완부)</strong> 통증</td><td>복통 + <strong>설사·裏急後重(이급후중)</strong>, 오심구토</td></tr>\n'
 '<tr><td><strong>시기</strong></td><td>분만 직후</td><td>흔히 <strong>분만 후 3~4일 이내</strong>, 보통 3일부터 호전</td><td>—</td><td>—</td><td>—</td></tr>\n'
 '<tr><td><strong>오한발열</strong></td><td>없음</td><td>' + h(2) + ' <strong>없음</strong></td><td><strong>있음</strong> ← 핵심 구분점</td><td>—</td><td>—</td></tr>\n'
 '<tr><td><strong>오로</strong></td><td>정상</td><td>' + h(2) + ' 양상·배출 <strong>이상 있음</strong><br/>(혈허: 적고 묽음 / 혈어: 적고 거무스레·덩어리)</td><td>오로 <strong>냄새 나쁨(악취)</strong></td><td>오로 <strong>변화 없음</strong></td><td>—</td></tr>\n'
 '<tr><td><strong>대변</strong></td><td>—</td><td>혈허형: 대변 건조</td><td>—</td><td><strong>대변 이상</strong> 동반</td><td><strong>적백색 농혈변</strong></td></tr>\n'
 '<tr><td><strong>촉진</strong></td><td>—</td><td>' + h(1) + ' 하복부 비교적 <strong>단단</strong><br/><span style="font-size:0.88em;">(변증: 혈허형 무르고 喜按(희안), 혈어형 拒按(거안))</span></td><td>拒按(거안)</td><td>—</td><td>—</td></tr>\n'
 '<tr><td><strong>검사</strong></td><td>—</td><td>' + h(1) + ' 실험실 검사 <strong>대부분 정상</strong> (자궁 복구 불충분 정도)</td><td>혈액·분비물 <strong>이상</strong>: WBC↑·CRP·ESR↑, 분비물 세균 검출</td><td>—</td><td>' + h(1) + ' <strong>대변검사 적혈구·백혈구 다량</strong></td></tr>\n'
 '<tr><td><strong>처치</strong></td><td><strong>보통 불필요</strong></td><td>변증 치료: 虛(허) 補而調之(보이조지) / 實(실) 通而調之(통이조지)</td><td>감염 치료</td><td>소화 치료</td><td>장 감염 치료</td></tr>\n'
 '<tr style="background:rgba(232,89,12,0.10);"><td><strong>⚠️ 기출 충돌 정리</strong></td><td colspan="5">'
 '① <strong>"혈허로 인해 나타난다" = 옳음</strong> — 정의는 어혈이지만 시험은 아침통≈산후복통으로 보고 혈허형을 인정(21학번).<br/>'
 '② <strong>시기</strong>: 야마 "3~4일 이내" — 선지 "3일 이내"(20학번 정답)·"3-4일 이내"(21학번 옳음) 둘 다 O.<br/>'
 '③ <strong>오한발열 없음 + 오로 이상 있음</strong>이 세트 — "오한발열 있음"이면 산욕감염, "오로 정상·이상 없음"이면 생리적/상식 쪽 설명이라 X.<br/>'
 '④ <strong>"강한 진통이라 병리적·반드시 처치"</strong> X — 경미한 통증은 생리적이라 보통 처치 불필요(20학번).<br/>'
 '⑤ <strong>"초산부에 많고 하복부 유연"</strong> X — <strong>경산부</strong>에 흔하고 총론 촉진은 <strong>단단</strong>(유연·喜按(희안)은 혈허형 변증 소견).<br/>'
 '⑥ <strong>"대변검사 적혈구·백혈구"</strong> = 산후이질복통 (아침통 X).'
 '</td></tr>\n'
 '</tbody></table></div>\n')

s2 = s[:a] + T0 + T1 + T2 + s[b:]
# fix our own explanation text (quiz stem/options untouched)
o = '兒枕痛(아침통)(생리적 산후 자궁수축통)은 분만 후 아랫배가 아픈 증상으로 주로 분만 후 3일 이내(1~3일)에 발생하며 저절로 소실된다.'
assert s2.count(o) == 1
s2 = s2.replace(o, '야마: 兒枕痛(아침통)(산후복통)은 흔히 <strong>분만 후 3~4일 이내</strong> 발생(보통 3일부터 호전)하므로 ②가 정답. 경미한 생리적 산후통은 저절로 소실되어 보통 처치가 필요 없다.')
print('card chars', len(s[a:b]), '->', len(T0 + T1 + T2))
if '--apply' in sys.argv:
    open(P, 'w', encoding='utf-8', newline='').write(s2); print('written')
