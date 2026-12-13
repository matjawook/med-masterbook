"""San misconception fixes batch 2 (2026-12-13)."""
import sys
P = '산과_기말핵심_기출마스터북.html'
R = [
 ('<strong>玉燭散(옥촉산)은 實熱(실열) 변비 처방으로 금기!</strong>',
  '<strong>玉燭散(옥촉산)은 陽明腑實(양명부실)형(實熱(실열) 변비) 처방 — 혈허진휴형에는 X</strong>'),
 ('과도 팽창 시 도뇨관 최소 24시간 유지 → 이후 4시간 내 잔뇨량 ≥200ml면 기능 저하.',
  '과도 팽창 시 도뇨관 최소 24시간 유지 → 도관 제거 <strong>4시간 후</strong> 배뇨 재평가(4시간 "이내" X), 잔뇨량 ≥200ml면 기능 저하.'),
 ('한약 병용 가능한 경우 많음(아래 4종).', '한약 병용 가능한 경우 많음(위 4종).'),
 ('脈數(맥수)를 보이는 경우는 熱瘀型', '脈數(맥삭)를 보이는 경우는 熱瘀型'),
 ('化瘀利水(화어리수)하는', '化瘀利水(화어이수)하는'),
 ('理氣解鬱(리기해울)', '理氣解鬱(이기해울)'),
]
ALL = [('舒肝解鬱(소간해울)', '舒肝解鬱(서간해울)')]
t = open(P, encoding='utf-8').read()
for o, n in R:
    assert t.count(o) == 1, (t.count(o), o[:60]); t = t.replace(o, n)
for o, n in ALL:
    assert t.count(o) >= 1, o; t = t.replace(o, n)
if '--apply' in sys.argv:
    open(P, 'w', encoding='utf-8', newline=''); open(P, 'w', encoding='utf-8', newline='').write(t); print('written')
