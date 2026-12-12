# 침구의학김 RC야마 빨간글씨 누락 반영 (9~14주차) — raw string replacements, each anchor must occur once.
import sys
H = lambda n: '<span class="rc-h">' + '♥' * n + '</span>'
P = lambda t: '<span class="rx-pill">' + t + '</span>'
SUB = lambda *kv: '<table class="sub-tbl"><tbody>' + ''.join(f'<tr><th class="sub-k">{k}</th><td class="sub-v">{v}</td></tr>' for k, v in kv) + '</tbody></table>'
R = [
# 9-1 急驚風: 大椎 근위→원위 (야마 우선)
('百會(백회·독맥)·印堂(인당·독맥/경외기혈)·水溝(수구·독맥)·大椎(대추·독맥)</span>', '百會(백회·독맥)·印堂(인당·독맥/경외기혈)·水溝(수구·독맥, 人中(인중))</span>'),
('<span class="rx-pill">合谷(합곡)·太衝(태충)·十宣(십선·경외기혈, 점자출혈)·陽陵泉(양릉천)</span>', '<span class="rx-pill">大椎(대추·독맥)·合谷(합곡)·太衝(태충)·十宣(십선·경외기혈, 점자출혈)·陽陵泉(양릉천)</span> <em>(야마: 大椎(대추)는 遠位(원위))</em>'),
# 9-2
('음식이상 (Marasmus vs Kwashiorkor)', '음식이상 — <strong>소모증(Marasmus)</strong>=만성 열량 부족, 근육·피하지방 소실·극도 쇠약 / <strong>콰시오르코르(Kwashiorkor)</strong>=단백질 부족, 부종·복부팽만·간비대·피부염·탈색모'),
# 9-3
('<td><strong>脾寒(비한) ★</strong><br/><em>(대부분 · 자정 후↑)</em></td>', '<td><strong>' + H(1) + '脾寒(비한) ★</strong><br/><em>(대부분 · 자정 후↑)</em></td>'),
('<strong>夜啼(야제) ★</strong><br/><span class="tag tag-exam">무조건출제</span>', '<strong>夜啼(야제) ★</strong><br/><em>출제: 증상 + 치료혈 함께</em><br/><span class="tag tag-exam">무조건출제</span>'),
# 9-4
('<td><strong>腎氣不足(신기부족)</strong></td>', '<td><strong>' + H(1) + '腎氣不足(신기부족)</strong></td>'),
# 9-5
('<strong>' + H(1) + '기능성 소화불량</strong></td>\n<td><strong>積癖(적벽)</strong>', '<strong>' + H(2) + '기능성 소화불량</strong></td>\n<td><strong>積癖(적벽)</strong>'),
# 9-6
('<em>폐렴 등 세균성 질환은 항생제 최우선!</em>', '<em>폐렴 등 세균성 질환은 항생제 최우선!</em> (+수액, 한방 치료 X · 시험에는 잘 내지 않음)'),
# 10-1, 10-2, 10-3
('<strong>★★부인과 다용 복부 아시혈 13개 ★★</strong>', '<strong>★★부인과 다용 복부 아시혈 13개 ★★</strong> <em>(한 개라도 빠지면 전체 오답 · 정자로 작성)</em>'),
('<strong>★★부인과 질환 중요 신경 3가지 ★★</strong>', '<strong>★★부인과 질환 중요 신경 3가지 ★★</strong> <em>(출제 가능: “부인과에서 중요한 신경 3가지를 쓰시오”)</em>'),
('수증가감(출제 예고)</strong>', '수증가감(출제 예고)</strong> <em>— 經早(경조)·經遲(경지) 둘 중 하나 출제 가능</em>'),
('<td class="kc">經亂(경란 · 불규칙)</td>', '<td class="kc">' + H(1) + '經亂(경란 · 불규칙)</td>'),
# 10-4
('<td>비경 · 內踝尖(내과첨) 上(상) 10촌 (內踝尖(내과첨)~슬관절 = 15촌, 外踝尖(외과첨)~슬관절 = 16촌)</td>', '<td>비경 · 內踝尖(내과첨) 上(상) 10촌 (內踝尖(내과첨)~슬관절 = 15촌, 外踝尖(외과첨)~슬관절 = 16촌). 地機(지기)는 <strong>자궁의 氣血(기혈) 순환을 도와 월경통·월경불순·대하</strong>에 사용</td>'),
# 10-5
('<strong>월경통 ★★<br/>(痛經(통경))</strong>', '<strong>' + H(2) + '월경통 ★★<br/>(痛經(통경))</strong>'),
# 10-6 음부소양증 기본치료혈
('<th class="sub-k">음부소양 奇癢難忍(기양난인)</th>', '<th class="sub-k">' + H(1) + '음부소양 기본치료혈</th><td class="sub-v">근위 ' + P('中極(중극)·下髎(하료)') + ' / 원위 ' + P('三陰交(삼음교)') + '</td></tr><tr><th class="sub-k">음부소양 奇癢難忍(기양난인)</th>'),
('<em>(습열: 血海(혈해)·陰陵泉(음릉천)·蠡溝(여구))</em>', '<em>(' + H(3) + '濕熱下注(습열하주): 血海(혈해)·陰陵泉(음릉천)·蠡溝(여구) / 肝絶陰虛(간절음허): 照海(조해))</em>'),
# 10-8, 10-9
('<td class="tbl-group"><strong>임신오조</strong></td>', '<td class="tbl-group"><strong>' + H(2) + '임신오조</strong></td>'),
('<strong>難産(난산) ★★</strong>', '<strong>' + H(1) + '難産(난산) ★★</strong>'),
# 11-1
('<strong>' + H(1) + 'SSRI · SNRI</strong></td>', '<strong>' + H(1) + 'SSRI · SNRI</strong><br/><em>★시험출제</em></td>'),
# 11-5, 11-6
('<strong>' + H(3) + '4) 頭風(두풍)·두통 자주 출제 (수증가감 미출제)</strong>', '<strong>' + H(3) + '4) 頭風(두풍)·두통 자주 출제 (수증가감 미출제)</strong> <em>— 원인 ' + H(1) + ': 본래 痰飮(담음)이 있거나 목욕 후 取凉(취량)·오래 臥床(와상)할 때 賊風(적풍)을 쐬어 風邪(풍사)가 뇌·項部(항부)로 침입</em>'),
# 11-7
('<strong>' + H(4) + '眩暈<br/>(현훈)</strong>', '<strong>' + H(4) + '眩暈<br/>(현훈)</strong><br/><em>★시험 자주 출제 언급</em>'),
# 11-8 健忘
('<td>列缺(열결) 淸頭明目(청두명목) 효과</td>', '<td>列缺(열결) 淸頭明目(청두명목) 효과<br/>' + H(3) + '<strong>수증가감 心脾兩虛(심비양허)</strong>: 心悸怔忡(심계정충)·失眠健忘(실면건망)·面色萎黃(면색위황)·四肢困倦(사지곤권)·食少便溏(식소변당), 苔薄(태박)·質淡(질담)·脈弱(맥약) → ' + P('心兪(심수)·脾兪(비수)·神門(신문)·三陰交(삼음교)') + '</td>'),
# 11-9 癡呆
('<td>인지 저하·기억력 감퇴</td>', '<td>인지 저하·기억력 감퇴<br/>' + H(2) + '<strong>수증가감 心腎不交(심신불교)</strong>: 腎水不升(신수불승)·心火無制(심화무제), 陰虛火旺(음허화왕) → 心悸(심계)·虛煩不眠(허번불면), 腦海空虛(뇌해공허)로 善忘難記(선망난기) → ' + P('志室(지실)·心兪(심수)·腎兪(신수)') + ' (+三陰交(삼음교)·神門(신문)·內關(내관))</td>'),
# 11-10 화병
('<tr><td class="kc">화병</td><td><span class="rx-pill">膻中(단중)', '<tr><td class="kc">화병</td><td>' + H(1) + '증상: 분노·우울·불안 등 정서 증상 + 가슴답답·두통·심계·잦은 한숨·건망·어깨/뒷목 통증·입마름·눈 피로·어지러움(신체화) / ' + H(1) + '사암침법: 上熱氣滯(상열기체)=<strong>心正格(심정격)</strong>, 忿怒(분노)·不安(불안)·憂鬱(우울)=<strong>心包正格(심포정격)</strong><br/><span class="rx-pill">膻中(단중)'),
# 12-1
('<td>Duloxetine(필기 SSRI 표기, 일반 SNRI 분류) — 요실금 약 중 원래 정신과 약<br/><strong>BPH = Benign Prostatic Hyperplasia</strong>(양성 전립선비대증 · 풀네임 쓰기 기출) → α-blocker <strong>doxazosin(카두라)</strong> · 5α-reductase inhibitor <strong>finasteride</strong>',
 '<td>Duloxetine(필기 SSRI 표기, 일반 SNRI 분류) — 요실금 약 중 원래 정신과 약 (11주차 SSRI 배운 것 기억하냐며 <strong>시험문제</strong>라고 언급)<br/><strong>BPH = Benign Prostatic Hyperplasia</strong>(양성 전립선비대증 · 풀네임 쓰기 기출) → ' + H(1) + 'PSA 검사 · ' + H(1) + 'α-blocker ' + H(2) + '<strong>doxazosin(카두라) — 제일 많이 사용</strong> · ' + H(1) + '5α-reductase inhibitor <strong>finasteride</strong>(프로스카·프로페시아, 탈모약; 여성은 ' + H(1) + 'minoxidil(미녹시딜))'),
# 12-2
('<strong>癃閉(융폐)</strong><br/><em>수증가감</em>', '<strong>癃閉(융폐)</strong><br/><em>수증가감 — ★膀胱濕熱(방광습열)·肺熱壅盛(폐열옹성) 둘 중 하나 출제</em>'),
# 12-4
('<td><strong>勞淋(노림)</strong></td>', '<td><strong>' + H(1) + '勞淋(노림)</strong></td>'),
('<td><strong>冷淋(냉림)</strong></td>', '<td><strong>' + H(3) + '冷淋(냉림)</strong></td>'),
# 12-5
('<td><strong>相火妄動(상화망동)</strong><br/><span class="tag tag-exam">무조건출제</span></td>', '<td><strong>相火妄動(상화망동)</strong><br/><em>★기본치료혈과 상화망동 둘 중 하나 출제</em><br/><span class="tag tag-exam">무조건출제</span></td>'),
# 12-7
('<strong>木腎(목신) ★</strong>', '<strong>' + H(1) + '木腎(목신) ★</strong>'),
('<strong>陰痿(음위) ★<br/>출제 4유형</strong>', '<strong>' + H(1) + '陰痿(음위) ★<br/>출제 4유형</strong>'),
# 12-8
('<strong>사암 노극 (六慾勞心焦思(육욕로심초사))</strong>', '<strong>사암 노극 (六慾勞心焦思(육욕로심초사))</strong><br/><em>★虛勞(허로)는 기본치료혈과 사암침법 둘 중 하나 출제</em>'),
# 12-9
('<strong>' + H(3) + '消渴證(소갈증) ★★</strong>', '<strong>' + H(3) + '消渴證(소갈증) ★★</strong><br/><em>예시 문항: 당뇨병에 쓰는 기본치료혈은?</em>'),
# 12-11
('<strong>七氣·九氣<br/>上氣(상기)</strong>', '<strong>七氣·九氣<br/>上氣(상기)</strong><br/><em>★사암침법 3가지(怒氣上方(노기상방)·思氣結(사기결)·驚氣亂方(경기란방)) 중 하나 출제</em>'),
# 12-12
('<strong>' + H(4) + '外感咳嗽<br/>(외감해수)</strong><br/><em>수증가감</em>', '<strong>' + H(4) + '外感咳嗽<br/>(외감해수)</strong><br/><em>수증가감 — ★風寒(풍한)·風燥(풍조) 둘 중 하나 출제</em>'),
# 12-14 汗證
('<td><strong>기본치료혈 8혈</strong></td>\n<td>교과서에 없어 교수님이 일부러 적어오신 혈위 (출제 가능!)</td>\n<td><span class="rx-pill">湧泉(용천)·然谷(연곡)·崑崙(곤륜)·曲池(곡지)·列缺(열결)·少商(소상)·大敦(대돈)·衝陽(충양)</span></td>',
 '<td><strong>' + H(2) + '盜汗(도한) 기본치료혈</strong></td>\n<td>야마 ♥♥ 기본치료혈. 개정 전 교과서 8혈(湧泉(용천)·然谷(연곡)·崑崙(곤륜)·曲池(곡지)·列缺(열결)·少商(소상)·大敦(대돈)·衝陽(충양))은 <strong>시험에 내지 않는다</strong>고 하심(야마)</td>\n<td><span class="rx-pill">肺兪(폐수)·陰都(음도)·五里(오리)·中極(중극)·氣海(기해)·間使(간사)·後谿(후계)·百勞(백로·경외기혈)</span><br/>陰虛火旺(음허화왕): 心兪(심수)·腎兪(신수)·太谿(태계)·勞宮(노궁)·神門(신문) / 盜汗不止(도한부지): 陰都(음도) 瀉(사)</td>'),
# 12-15
('<strong>痰飮證<br/>(담음증)</strong>', '<strong>痰飮證<br/>(담음증)</strong><br/><em>★3개(기본치료혈·寒痰咳嗽更兼風(한담해수갱겸풍)·痰膈涎悶(담격연민)) 중 하나 출제</em>'),
# 13-1 곽란
('<td><span class="rx-pill">神闕(신궐·임맥) 灸(구)</span></td>', '<td class="has-sub-tbl">' + SUB(('近位(근위)', P('神闕(신궐·임맥) 灸(구)·中脘(중완)')), (H(1) + '遠位(원위)', P('關衝(관충)·陰陵泉(음릉천)·承山(승산)·陽輔(양보)·太白(태백)·大都(대도)·中封(중봉)·解谿(해계)·坵墟(구허)·公孫(공손)')), (H(1) + '濕霍亂(습곽란)', '上吐下瀉(상토하사)로 傷(상)한 물질이 배출되어 死者(사자)가 적음 (乾霍亂(건곽란)=吐利不得(토리부득) → 死者(사자) 많음)')) + '</td>'),
# 13-2
("<td>'혈 많은 건 출제 어려움', 內關(내관) 이번 시험 미출제</td>", "<td>'혈 많은 건 출제 어려움', 內關(내관) 이번 시험 미출제<br/>" + H(1) + "濕痰(습담) 구토: 時時惡心(시시오심)·胸痞眩暈(흉비현훈)·痰涎(담연) 많은 토물·心悸怔忡(심계정충)·淸水(청수)/豆汁(두즙) 같은 구토물</td>"),
# 14-1 뇌경색 약물
('<td class="sub-v">혈전용해제(IV tPA 3시간 내 / IA UK 3~12시간 내), 항혈소판제, 항응고제</td>',
 '<td class="sub-v">' + H(1) + '혈소판 억제제(aspirin·ticlopidine·clopidogrel·triflusal) / ' + H(1) + '항응고제(heparin·warfarin: 색전성·진행성 뇌경색) / ' + H(1) + '혈전용해제(' + H(1) + 'rt-PA = recombinant tissue type plasminogen activator·urokinase): ' + H(1) + '6시간 내(중대뇌동맥 3~4시간) tPA, 4시간 이내 시행해야 효과, 심한 뇌출혈 부작용 주의 (IV tPA 3시간 내 / IA UK 3~12시간 내)</td></tr><tr><th class="sub-k">' + H(1) + '<strong>뇌압강하</strong></th><td class="sub-v">큰 경색 → 뇌압상승 → 뇌관류압↓·경색 범위 확대·뇌간 압박 사망 → 뇌압을 낮추는 치료 필요</td>'),
('<th class="sub-k"><strong>적절한 혈압 유지</strong></th>', '<th class="sub-k">' + H(1) + '<strong>적절한 혈압 유지</strong></th>'),
]
# NEW rows (4-col tables: group | sub | desc | points)
ROWS = [
# 10-7 젖분비저하 — 임신오조 행 앞
('<td class="tbl-group"><strong>' + H(2) + '임신오조</strong></td>', 'before',
 '<tr>\n<td class="tbl-group"><strong>' + H(2) + '젖분비저하</strong></td>\n<td><strong>乳少(유소) 기본치료혈</strong></td>\n<td>乳根(유근)=유두 아래, 膻中(단중)=아시혈 · 처방 通乳湯(통유탕)</td>\n<td class="has-sub-tbl">' + SUB(('근위', P('乳根(유근)·膻中(단중)(灸(구))·肝兪(간수)·脾兪(비수)')), ('원위', P('少澤(소택)(出血(출혈))·足三里(족삼리)·三陰交(삼음교)·合谷(합곡)·間使(간사)·曲池(곡지)'))) + '</td>\n</tr>\n'),
# 12-6 血疝 — 疝證 행 그룹 뒤에 별도 행
('<td class="tbl-group" rowspan="2"><strong>疝證(산증)</strong><br/><em>寒疝(한산)</em></td>', 'before',
 '<tr>\n<td class="tbl-group"><strong>' + H(1) + '血疝(혈산)</strong></td>\n<td><strong>서혜림프부 병증</strong></td>\n<td>黃瓜(황과) 같은 結塊(결괴)한 종물이 소복 양쪽/한쪽, 서혜부 橫骨(횡골) 양단 約紋(약문) 중에 발생 (초기 杏核(행핵) → 계란 크기, 단단·저리고 아픔, 紅腫灼熱(홍종작열)/미열, 화농 가능)</td>\n<td>' + P('血海(혈해)·中極(중극)') + ' (筋疝(근산) 병용)</td>\n</tr>\n'),
# 11-2~11-5 外感·內傷頭痛 — 痰濁頭痛 행 뒤 (2열 표)
('<td><strong>2) 鬱症(울증) ★시험출제★</strong></td>', 'before',
 '<tr><td><strong>' + H(2) + '外感頭痛(외감두통) · 內傷頭痛(내상두통)</strong></td><td class="has-sub-tbl">' + SUB(
   (H(2) + '外感頭痛(외감두통)', H(1) + '감기기운·惡寒(오한)·맑은 콧물 → ' + H(1) + P('風池(풍지)·百會(백회)·太陽(태양)·合谷(합곡)·列缺(열결)·後谿(후계)')),
   (H(3) + '肝陽上亢頭痛(간양상항두통)', H(1) + '두통+현훈, 心煩易怒(심번이노)·不眠(불면)·神志不定(신지부정), 때로 脇痛(협통) → ' + P('風池(풍지)·頷厭(함염)♥·太衝(태충)·後谿(후계)·三陰交(삼음교)')),
   (H(1) + '腎精虛頭痛(신정허두통)', '머리가 텅 빈 느낌+현훈, 腰痛痠軟(요통산연)·遺精(유정)·耳鳴(이명) → ' + P('百會(백회)·腦空(뇌공)·腎兪(신수)·懸鍾(현종)·太谿(태계)')),
   (H(1) + '氣血兩虛頭痛(기혈양허두통)', '두통이 심하지 않고 지속, 과로 시 악화, 心悸怔忡(심계정충)·神疲少力(신피소력)·面色不華(면색불화)·食慾不振(식욕부진) → ' + P('百會(백회)·心兪(심수)·脾兪(비수)·足三里(족삼리)·三陰交(삼음교)')),
   ('자침 포인트', H(1) + '頷厭(함염)·率谷(솔곡) 등 ' + H(1) + '측두근을 풀어주는 것이 중요 — 자침 시 측두동맥 주의')) + '</td></tr>\n'),
# 12-13 內傷咳嗽 — 外感咳嗽 표 바로 다음(風燥 행 뒤): 다음 행 앞에 삽입 위해 'after' 처리
('<span class="rx-pill">風門(풍문)·風府(풍부)·肺兪(폐수)·太淵(태연)·復溜(복류)</span>', 'after',
 '<tr>\n<td class="tbl-group"><strong>' + H(1) + '內傷咳嗽<br/>(내상해수)</strong></td>\n<td><strong>' + H(1) + '肺腎陰虛(폐신음허)</strong> / 脾腎陽虛(비신양허)</td>\n<td>내상해수 기본치료혈</td>\n<td class="has-sub-tbl">' + SUB(('肺腎陰虛(폐신음허) 근위', P('肺兪(폐수)·腎兪(신수)·中府(중부)')), ('肺腎陰虛(폐신음허) 원위', P('尺澤(척택)·列缺(열결)·太谿(태계)·照海(조해)·三陰交(삼음교)·行間(행간)')), ('脾腎陽虛(비신양허)', '근위 ' + P('脾兪(비수)·肺兪(폐수)·膏肓兪(고황수)·中脘(중완)') + ' / 원위 ' + P('足三里(족삼리)'))) + '</td>\n</tr>\n'),
# 12-10 호흡기 양약 — 七氣·九氣 행 앞
('<strong>七氣·九氣<br/>上氣(상기)</strong>', 'before',
 '<tr>\n<td class="tbl-group"><strong>호흡기 양약</strong><br/><em>(교수님 PPT)</em></td>\n<td><strong>약물 5종</strong></td>\n<td>각 ♥</td>\n<td class="has-sub-tbl">' + SUB(('진해거담제', H(1) + '코테인(코푸시럽) + 항히스타민제'), ('코감기', H(1) + '슈도에페드린 · 항히스타민제'), ('천식', H(1) + '싱글레어(montelukast)'), ('해열진통제', H(1) + '아세트아미노펜 — 간 부담↑'), ('소염진통제', H(1) + '이부프로펜 — 위장장애↑, 간 부담은 상대적으로↓')) + '</td>\n</tr>\n'),
]
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
bad = 0
for a, b in R:
    c = s.count(a)
    if c != 1: print('MISS', c, a[:90]); bad += 1; continue
    s = s.replace(a, b)
for a, where, row in ROWS:
    c = s.count(a)
    if c != 1: print('MISSROW', c, a[:90]); bad += 1; continue
    i = s.find(a)
    if where == 'before':
        j = s.rfind('<tr', 0, i); s = s[:j] + row + s[j:]
    else:
        j = s.find('</tr>', i) + len('</tr>'); s = s[:j] + '\n' + row.rstrip('\n') + s[j:]
print('bad', bad)
if bad == 0 and '--dry' not in sys.argv:
    open(p, 'w', encoding='utf-8').write(s); print('written')
