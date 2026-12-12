# 약침학 RC야마 수정3·4 + 11주차 일반야마 수정1 반영
import sys
H = lambda n: '<span class="rc-h">' + '♥' * n + '</span>'
R = [
('<th class="sub-k">급성 통증</th><td class="sub-v">6주 이내, 유해자극이 원인 — 냉각·진통제로 조절 (치통·수술 후·감염)</td></tr><tr><th class="sub-k">만성 통증</th><td class="sub-v">6주 이상(책에 따라 2~3개월), 심리·행동·환경 요인 개입',
 '<th class="sub-k">급성 통증</th><td class="sub-v">6주 이내, 유해자극이 원인 — ' + H(1) + '보통 갑작스럽게 발생하고 ' + H(1) + '시간이 지나면 자연소실되기도 함, 냉각·진통제로 조절 (치통·수술 후·감염)</td></tr><tr><th class="sub-k">만성 통증</th><td class="sub-v">' + H(1) + '급성통증이 적절히 조절되지 못하여 6주 이상(책에 따라 2~3개월) 지속, ' + H(1) + '심리적·행동적·환경적 원인 동반 · ' + H(1) + '유해자극 없이도 통증을 경험'),
('<th class="sub-k">염증성 → 약침</th>', '<th class="sub-k">신경가소성</th><td class="sub-v">' + H(1) + '반복적인 유해자극은 신경계의 변화를 야기함(Neural plasticity) → 말초·중추 민감화, ' + H(1) + '역치의 감소</td></tr><tr><th class="sub-k">염증성 → 약침</th>'),
('<td class="sub-v">' + H(1) + '명백한 신경손상 없음 (다수, RSD) — 치료 잘 됨</td></tr><tr><th class="sub-k"><strong>2형</strong></th><td class="sub-v">명백한 신경손상 (작열통)',
 '<td class="sub-v">명백한 신경손상 없음 (다수, RSD) — 치료 잘 됨</td></tr><tr><th class="sub-k"><strong>2형</strong></th><td class="sub-v">' + H(1) + '명백한 신경손상 (작열통)'),
('<td class="sub-v">1972년 Robert Maigne (' + H(2) + 'Maigne’s 증후군)</td>', '<td class="sub-v">1972년 Robert Maigne (' + H(2) + 'Maigne’s 증후군) — lumbodorsal syndrome / posterior ramus syndrome으로도 불림</td>'),
('흉요추접합부 증후군은 Rovert Maigne에 의해 명명된 질환으로 Magine’s syndrome', '흉요추접합부 증후군은 Robert Maigne에 의해 명명된 질환으로 Maigne’s syndrome'),
('<td class="sub-v"><strong>' + H(2) + '의자에서 일어나는 등 자세변경 시</strong></td>', '<td class="sub-v"><strong>대부분 일측성이며 ' + H(2) + '의자에서 일어나는 등 자세변경 시 통증이 심해짐</strong></td>'),
(H(2) + '대부분 일측성, ' + H(1) + '절뚝거림</td>', H(2) + '대부분 일측성, 배변 시 통증 · 천장관절 부위 통증 · 하지 후면부 통증 및 ' + H(1) + '절뚝거림</td>'),
('<td class="sub-v">하쌍자근 · 대퇴방형근 등</td>', '<td class="sub-v">하쌍자근(Inferior gemellus) · 대퇴방형근(Quadratus femoris) 등</td>'),
('<span class="rc-h">♥</span>지실(志室, BL52) 하방.</td>', '<span class="rc-h">♥</span>지실(志室, BL52) 하방 약 2cm. 장근: 족소양담경 오추(五樞(오추), GB27).</td>'),
# 족관절: 전경골근·후경골근·장비골근·단비골근·제3비골근 ♥1→♥2
('<td class="sub-v"><span class="rc-h">♥</span>전경골근 · 장지신근 · <span class="rc-h">♥</span>제삼비골근 · 장모지신근</td>', '<td class="sub-v">' + H(2) + '전경골근 · 장지신근 · ' + H(2) + '제삼비골근 · 장모지신근</td>'),
('족저근 · <span class="rc-h">♥</span>장·단비골근 · <span class="rc-h">♥</span>후경골근', '족저근 · ' + H(2) + '장·단비골근 · ' + H(2) + '후경골근'),
('<td class="sub-v"><span class="rc-h">♥</span>장비골근 · <span class="rc-h">♥</span>단비골근 · <span class="rc-h">♥</span>제삼비골근 · 장지신근</td>', '<td class="sub-v">' + H(2) + '장비골근 · ' + H(2) + '단비골근 · ' + H(2) + '제삼비골근 · 장지신근</td>'),
('<td class="sub-v"><span class="rc-h">♥</span>전경골근 · <span class="rc-h">♥</span>후경골근 · 장모지신근', '<td class="sub-v">' + H(2) + '전경골근 · ' + H(2) + '후경골근 · 장모지신근'),
# 흉요건막 부착근 (요부염좌 행 아래 하위표 행으로)
('<tr><th class="sub-k">관련통</th>', '<tr><th class="sub-k">' + H(1) + '흉요건막 부착근</th><td class="sub-v">Multifidus(다열근) · Transversus abdominis(복횡근) · Quadratus lumborum(요방형근) + 척추기립근군 · 광배근 · 대둔근 · 내복사근 (대요근 X)</td></tr><tr><th class="sub-k">관련통</th>'),
]
p = sys.argv[1]; s = open(p, encoding='utf-8').read(); bad = 0
for a, b in R:
    c = s.count(a)
    if c != 1: print('MISS', c, a[:100]); bad += 1; continue
    s = s.replace(a, b)
print('bad', bad)
if bad == 0 and '--dry' not in sys.argv: open(p, 'w', encoding='utf-8').write(s); print('written')
