# 간계내과학 RC야마 수정3 대조 — heart count fixes (HEARTS, hearts_apply.py) + missing content (REPL, run this file)
H = lambda n: '<span class="rc-h">' + '♥' * n + '</span>'

REPL = [
# m4-1 감시검진: 6개 묶음을 야마 위치로 분리(♥1 / ♥6)
('<span class="rc-h">♥♥♥♥♥♥</span><strong>감시검진이 간암 환자의 생존율 향상에 큰 영향을 미치므로 고위험군에서는 간세포암종의 감시검사가 매우 유용하다!</strong>',
 H(1) + '<strong>감시검진이 간암 환자의 생존율 향상에 큰 영향을 미치므로 ' + H(6) + '고위험군에서는 간세포암종의 감시검사가 매우 유용하다!</strong>'),
# m4-1 종양표지자 라벨 ♥♥♥♥ 제거(야마는 AFP·PIVKA-II 6개 1묶음)
('<td class="kc"><span class="rc-h">♥♥♥♥</span><strong>간암 종양표지자</strong></td>', '<td class="kc"><strong>간암 종양표지자</strong></td>'),
# m7-1 RES 분해 위치 ♥
('파괴 및 재이용: 수명 말기에 <strong>세망내피계', '파괴 및 재이용: 수명 말기에 ' + H(1) + '<strong>세망내피계'),
# m6-3 급성 담관염 혈액검사 (NEW)
('2mm 이하의 작은 담석도 쉽게 발견할 수 있다!</strong>',
 '2mm 이하의 작은 담석도 쉽게 발견할 수 있다!</strong> 급성 담관염 혈액검사: 백혈구 증가 · ' + H(1) + 'AST·ALT 증가 · ALP 상승 · 고빌리루빈혈증 · 저알부민혈증.'),
# m6-3 담도 질환 주요증상 (NEW, 담석 산통 하위표 앞에 행 추가)
('<tr><th class="sub-k">합병증 의심</th>',
 '<tr><th class="sub-k">주요증상</th><td class="sub-v">疼痛(동통: ' + H(1) + '우상복부 동통) · 黃疸(황달) · 發熱(발열: 폐색·담석 염증 시, ' + H(1) + '급성담낭염에서 흔하고 만성형은 흔하지 않음) · 食難化(식난화: 지방성분 소화장애)</td></tr><tr><th class="sub-k">합병증 의심</th>'),
# m6-5 PBC 말기 (NEW)
(H(1) + '말기(간기능상실) → 일반 간경변 치료, 간이식만이 유일한 치료',
 H(1) + '말기(간기능상실) → 일반 간경변 치료, 간이식만이 유일한 치료 — 끝내 ' + H(1) + '간성뇌병증, 식도정맥류 출혈 치료 불응으로 사망'),
# m7-1 태아시기 조혈 (NEW)
('<tr><th class="sub-k"><span class="rc-h">♥</span> 임신 직후 수주</th>',
 '<tr><th class="sub-k">' + H(1) + ' 원칙</th><td class="sub-v">태아시기에는 간장·비장·골수에서 조혈 → 성인은 주로 골수만 造血機能(조혈기능)</td></tr><tr><th class="sub-k"><span class="rc-h">♥</span> 임신 직후 수주</th>'),
# merged-span cases with a space before <strong>
('<span class="rc-h">♥♥</span>간경변증을 비롯한 만성간질환에서는 <strong>補虛補脾', H(1) + '간경변증을 비롯한 만성간질환에서는 <strong>補虛補脾'),
('② <span class="rc-h">♥♥</span> <strong>Murphy’s sign</strong>', '② ' + H(1) + ' <strong>Murphy’s sign</strong>'),
('<th class="sub-k"><span class="rc-h">♥♥</span> <strong>EPO</strong></th>', '<th class="sub-k">' + H(1) + ' <strong>EPO</strong></th>'),
]

HEARTS = [
# A. count fixes
dict(sec='m1-3', a='ADH 처리 한계(1일 약 160g', n=2),
dict(sec='m1-4', a='AST·ALP·GGT·ALT·TG·콜레스테롤 상승', n=2),
dict(sec='m4-1', a='가장 큰 위험요인은 만성 B형 간염', n=2),
dict(sec='m4-1', a='간세포암은 단순 해부학적 종양 크기', n=1),
dict(sec='m6-1', a='1일 분비량', n=1),
dict(sec='m6-3', a='약 90%에서 무증상성 담석', n=1),
dict(sec='m7-2', a='vWF 기능 1', n=2),
# B. hearts on existing content
dict(sec='m2-2', a='5 ~ 6점 = Class A', n=1),
dict(sec='m3-2', a='급속히 깊은 혼수에 빠져 수일~수주 지속', n=1),
dict(sec='m5-2', a='Type 1', n=1),
dict(sec='m5-2', a='간에서 구리와 결합해 혈관으로 이동시키는', n=1),
dict(sec='m6-2', a='비만, 콜레스테롤 과다섭취, 경구피임제 복용', n=1),
dict(sec='m6-2', a='다산한 30~40대 이후 여성(3F/4F)', n=1),
dict(sec='c5-leukemia-cls', a='MPO(peroxidase) 음성', n=1),
dict(sec='c7-neutropenia', a='범혈구감소증 유발 질환(', n=1),
]

if __name__ == '__main__':
    import sys
    import re
    p = sys.argv[1]; s = open(p, encoding='utf-8').read(); bad = 0
    while True:
        s2 = re.sub(r'<span class="rc-h">(♥+)</span><span class="rc-h">(♥+)</span>', r'<span class="rc-h">\1\2</span>', s)
        if s2 == s: break
        s = s2
    for o, n in REPL:
        c = s.count(o)
        if c != 1: print('FAIL x%d: %s' % (c, o[:90])); bad += 1; continue
        s = s.replace(o, n)
    print('repl', len(REPL), 'fails', bad)
    if not bad and '--dry' not in sys.argv: open(p, 'w', encoding='utf-8').write(s); print('written')
