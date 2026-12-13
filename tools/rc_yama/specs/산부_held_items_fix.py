"""Resolve the items held back by the misconception pass, checked against the RC yama PDFs.

Usage: python -X utf8 tools/rc_yama/specs/산부_held_items_fix.py [--apply]
Confirmed as-is (no edit): 산과 p.130 舌紅, 부인과 p.18 苔薄黃, p.176 濟生腎氣丸, p.88 HIFU.
"""
import sys

H = '<span class="rc-h">♥</span>'
EDITS = {
    '산과_기말핵심_기출마스터북.html': [
        # yama p.12: 보기+지혈 is the effect of the formula, 黑薑 being the key herb for it
        ('加蔘生化湯(가삼생화탕)의 黑薑(흑강)은 보기지혈)',
         '加蔘生化湯(가삼생화탕): 보기+지혈, 특히 黑薑(흑강))'),
        # yama p.43 (definition) vs p.53 (usual rise in uterine infection)
        ('<strong>발열 자체가 가장 중요한 진단 기준</strong> (보통 ≥38.3℃)',
         '<strong>발열 자체가 가장 중요한 진단 기준</strong> (보통 ≥38.3℃ / 산욕열 정의는 ≥38.0℃)'),
    ],
    '부인과_기말핵심_기출마스터북.html': [
        # yama p.165: the U-shaped band is 치골내장근, not the whole levator ani
        (f'항문거근: 치골과 질·직장 측벽에 붙는 {H} U자형 두꺼운 근육띠',
         f'항문거근 중 치골내장근이 치골과 질·직장 측벽에 붙는 {H} U자형 두꺼운 근육띠'),
        # levator ani rows sat inside the ligament row; give them their own row, 치골직장근 -> 치골항문근
        (f'</td></tr><tr><th class="sub-k">★ 항문거근</th><td class="sub-v">2025 국시 1번! = {H} 장골미골근(넓고 얇은 판) + {H} 치골내장근</td></tr>'
         f'<tr><th class="sub-k">U자형</th><td class="sub-v"><strong>치골직장근·{H} 치골미골근</strong> (장골미골근은 U자형 X)</td></tr></tbody></table></td></tr>',
         f'</td></tr></tbody></table></td></tr>\n<tr><td class="kc">★ 항문거근 구성</td><td class="has-sub-tbl"><table class="sub-tbl"><tbody>'
         f'<tr><th class="sub-k">항문거근</th><td class="sub-v">2025 국시 1번! = {H} 장골미골근(넓고 얇은 판) + {H} 치골내장근</td></tr>'
         f'<tr><th class="sub-k">치골내장근</th><td class="sub-v">= <strong>{H} 치골미골근 + {H} 치골항문근</strong> → U자형 (장골미골근은 U자형 X)</td></tr></tbody></table></td></tr>'),
    ],
}

for path, edits in EDITS.items():
    t = open(path, encoding='utf-8', newline='').read()
    assert '\r\n' not in t, path
    for old, new in edits:
        assert t.count(old) == 1, (path, t.count(old), old[:60])
        t = t.replace(old, new)
    if '--apply' in sys.argv:
        open(path, 'w', encoding='utf-8', newline='').write(t)
    print('ok', path, len(edits), 'applied' if '--apply' in sys.argv else 'dry')
