"""Bu misconception fixes (2026-12-13). Batches selected by --b N."""
import sys
P = '부인과_기말핵심_기출마스터북.html'
B = {0: [('선지에 "二陰煎"으로 복기', '선지에 "二陰煎(이음전)"으로 복기')], 1: [
 ('(陰痛(음통)은 陰瘡(음창)에 포함 안 됨!)', '(陰瘡(음창)으로 인한 통증은 陰痛(음통) 범주에서 제외 — 두 질환은 별개)'),
 ('陰冷(음냉) 寒濕瘀阻(한습어조) — 天台烏藥散', '陰冷(음냉) 寒濕痰阻(한습담조) — 天台烏藥散'),
 ('<small>(二陰煎(이음전) 아님 주의)</small>', '<small>(二陰煎(이음전)과 다른 처방 — 독음이 같아 20학번 선지에 "二陰煎(이음전)"으로 복기됐고, 해설지는 바른 연결로 처리)</small>'),
]}
ALL = {1: [('易黃湯(이황탕)', '易黃湯(역황탕)')]}
b = int(sys.argv[sys.argv.index('--b') + 1])
t = open(P, encoding='utf-8').read()
for o, n in B.get(b, []):
    assert t.count(o) == 1, (t.count(o), o[:60]); t = t.replace(o, n)
for o, n in ALL.get(b, []):
    assert t.count(o) >= 1, o; t = t.replace(o, n)
if '--apply' in sys.argv:
    open(P, 'w', encoding='utf-8', newline='').write(t); print('written batch', b)
