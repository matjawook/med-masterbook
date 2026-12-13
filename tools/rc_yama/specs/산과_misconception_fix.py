"""San misconception fixes (2026-12-13). Raw (old,new) replacements; ALL=replace every occurrence."""
import sys
P = '산과_기말핵심_기출마스터북.html'
R = [
 # 三衝 prognosis swapped in 19-69 explanation (yama p15: 衝胃 五死五生, 衝肺 十全一二)
 ('敗血衝肺(패혈충폐)(面赤嘔逆欲死(면적구역욕사)), 敗血衝胃(패혈충위)(嘔惡腹滿脹痛(구오복만창통), 十全一二(십전일이)) 세 가지',
  '敗血衝胃(패혈충위)(飽悶嘔惡(포민구오)·腹滿脹痛(복만창통), 五死五生(오사오생)), 敗血衝肺(패혈충폐)(面赤嘔逆欲死(면적구역욕사), 十全一二(십전일이)) 세 가지'),
 # 三急 source (yama p15: 張氏醫通)
 ('産後三急(산후삼급) — 《醫宗金鑑(의종금감)》', '産後三急(산후삼급) — 《張氏醫通(장씨의통)》'),
 ('2개월 <em>(기출 주의: 일부 족보에서 大滿月(대만월)=산후 1개월로 출제)</em>',
  '2개월 <em>(선지 "大滿月(대만월)=산후 1개월"은 X — 1개월은 小滿月(소만월))</em>'),
 ('(비위·胃氣(위기) 보호, 유즙 감소 방지 X)', '(비위·胃氣(위기)를 보호해 유즙 감소를 막음)'),
 ('→ 3~4일 적색오로(lochia rubra, 혈액 혼합) → 22~27일 <span class="rc-h">♥</span> 장액성 오로',
  '→ 이후 3~4일간 적색오로(lochia rubra, 혈액 혼합) → 그다음 <span class="rc-h">♥</span> 장액성 오로가 22~27일 동안'),
 ('兩地湯(양지탕) 합 二陰煎(이음전). 濕熱', '兩地湯(양지탕) 합 二至丸(이지환)(19학번 선지는 "이음전"으로 복기). 濕熱'),
 ('아침통은 분만 후 아랫배에 <strong>경미한</strong> 진통이 느껴지는 생리적 현상으로, 저절로 사라지므로 보통 처치가 필요 없다. (p.38)',
  '분만 후 아랫배의 <strong>경미한</strong> 진통은 자궁 복구 과정인 <strong>생리적 산후통</strong>이라 저절로 사라지므로 보통 처치가 필요 없다. 아침통(치료 대상 산후복통)은 이것과 구분되는 병적 복통이지만, 선지처럼 "강한 진통 → 반드시 처치"로 단정하는 문장은 X. (p.38)'),
]
ALL = [('(맥세수', '(맥세삭'), ('(맥부수', '(맥부삭')]

t = open(P, encoding='utf-8').read()
for o, n in R:
    assert t.count(o) == 1, (t.count(o), o[:60])
    t = t.replace(o, n)
for o, n in ALL:
    assert t.count(o) >= 1, o
    t = t.replace(o, n)
if '--apply' in sys.argv:
    open(P, 'w', encoding='utf-8', newline='').write(t)
    print('written')
else:
    print('dry ok')
