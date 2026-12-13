"""Build the hidden combined core book for 부인과 + 산과 (pv/core_obgyn.bin) and its portal link (pv/core_link.bin).

The book opens with a mind map (subject -> chapter flow -> sub-topics with top-heart keywords and
key formulas), then the per-subject exam-room summaries built by tools/sum_build.py.
Everything is AES-GCM encrypted with the shared pv key (KMED_PV_PW); nothing readable is committed.

usage: python -X utf8 tools/core_build.py <bu_sum_dump.html> <san_sum_dump.html>
"""
import json, os, re, sys
from bs4 import BeautifulSoup
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

pw = os.environ.get('KMED_PV_PW', '')
if not pw:
    sys.exit('KMED_PV_PW required')
bu_dump, san_dump = sys.argv[1], sys.argv[2]

SUBJ = [
    ('부인과', '부인과_기말핵심_기출마스터북.html', '#7a4a2e', {
        'sec-w10': '외음부 증상 4가지: 陰痛(음통) → 陰瘡(음창) → 陰痒(음양) → 陰冷(음냉)',
        'sec-w11': '감염: STI 역학·원인체 → 박테리아(매독) → 바이러스·원충 → 급성 PID(후유증·진단·감별·항생제)',
        'sec-w12': '만성 PID → 덩어리 癥瘕(징가) → 자궁근종 → 자궁목암(CIN·병기)',
        'sec-w13': '부인암: 자궁내막암·육종 → 난소종양(낭종·상피성·병기) → GTD/GTT → 완화의료·냉증',
        'sec-w14': '유방(해부·감별 → 종양·乳癖(유벽)) → 비뇨부인과(해부 → 과민성방광·요실금·UTI → 陰挺(음정))',
    }),
    ('산과', '산과_기말핵심_기출마스터북.html', '#d9480f', {
        'sec-w9': '분만이 막힘(골반·연조직) → 難産(난산) 변증 3형 → 胞衣不下(포의불하) → 산후병 총론(삼병·삼충·삼급·삼심·삼금)',
        'sec-w10': '출산 직후: 오로가 안 멈춤 / 안 나옴 → 아침통(산후복통) → 산욕기 감염 → 산후발열',
        'sec-w11': '신경·정신: 경증·탄탄 → 정신이상·실면 → 장: 대변난·설사',
        'sec-w12': '비뇨기: 임통 vs 불통 vs 빈삭·실금 → 산후풍(3대 계통·진단기준)',
        'sec-w13': '몸 전체: 신통·요통 → 혈훈·허로·자한도한·부종 → 유방 병증(결유·유즙자출·유옹)',
    }),
]
STOP = {'정의', '제외', '검사', '치료', '기전', '임상증상', '위험요인', '병기', '진단', '원인', '증상', '급성', '만성', '요실금', '해부·발생', '발달·위험', '수술·항호르몬요법'}
PALS = {'부인과': ['#c0582f', '#8d5a3b', '#b7791f', '#a3401c', '#9c6644'],
        '산과': ['#e8590c', '#b7791f', '#c0582f', '#f08c00', '#a3401c']}
PAL = PALS['부인과']


def txt(e):
    return ' '.join(e.get_text(' ').split())


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def clip(s, n):
    return s if len(s) <= n else s[:n - 1].rstrip() + '…'


def hearts(e):
    runs = [len(r) for r in re.findall('♥+', e.get_text())]
    return min(max(runs), 3) if runs else 0


def clean(s):
    return re.sub(r'\s+', ' ', s.replace('♥', '').replace('🔥', '')).strip(' ·')


def leaves(card):
    hd = card.find('div', class_='card-header', recursive=False)
    title = clean(txt(hd.find('span'))) if hd and hd.find('span') else ''
    rx = ''
    for t in (hd.select('.tag') if hd else []):
        if '💊' in t.get_text() and re.search(r'[\u3400-\u9fff]+\([가-힣]', t.get_text()):
            rx = clean(txt(t).replace('💊', ''))  # formula names only, not generic tag labels
    kws = {3: [], 2: [], 1: []}
    for tr in card.select('tr'):
        if tr.find_parent(class_=re.compile(r'exam-ana-card|quiz-card|quiz-feedback')):
            continue
        cells = tr.find_all(['th', 'td'], recursive=False)
        if len(cells) < 2:
            continue
        h = hearts(cells[0]) or hearts(tr)
        if not h:
            continue
        lab = re.split(r'\s+\(', clean(txt(cells[0])))[0]
        lab = clip(re.sub(r'^([①-⑩]|\d+\.)\s*', '', lab), 22)
        if lab in STOP or len(lab) <= 2:
            continue
        if lab and all(lab not in v for v in kws.values()):
            kws[h].append(lab)
    pick = (kws[3] + kws[2])[:5] or kws[1][:3]
    return title, rx, pick


import math


def short(t, n):
    t = re.sub(r'^\d+(-\d+)?\.\s*', '', t)
    t = re.split(r' · | — |: | \(', t)[0].strip()
    t += ')' * (t.count('(') - t.count(')'))  # '陰痒(음양: …)' split at ':' -> close the paren
    if len(t) > n and '(' in t:  # drop a trailing parenthetical rather than cutting inside it
        t = re.sub(r'\([^()]*(\([^()]*\))?[^()]*\)?$', '', t).strip() or t
    if len(t) > n:
        t = t[:n - 1].rstrip()
        if t.count('(') > t.count(')'):
            t = t[:t.rindex('(')].rstrip()
        t += '…'
    return t


def tw(t, fs):
    # rough rendered width: Hangul/Hanja ~1em, ASCII ~0.55em
    return sum(fs * (0.55 if ord(ch) < 0x1100 else 0.98) for ch in t)


def radial(name, col, chs):
    """chs = [(chapter_label, color, [leaf_label, ...]), ...] -> SVG spider map with the subject in the centre."""
    L = sum(len(c[2]) for c in chs) or 1
    RX1, RY1, RX2, RY2 = 215, 165, 375, 285
    out, k = [], 0
    nodes = []
    for ci, (lab, c, lvs) in enumerate(chs):
        angs = []
        for lv in lvs:
            th = math.radians(-90 + (k + 0.5) * 360 / L); k += 1
            angs.append(th)
        ca = math.atan2(sum(math.sin(t) for t in angs), sum(math.cos(t) for t in angs)) if angs else 0
        cx, cy = RX1 * math.cos(ca), RY1 * math.sin(ca)
        out.append(f'<path d="M0,0 Q{cx * 0.45:.0f},{cy * 0.9:.0f} {cx:.0f},{cy:.0f}" stroke="{c}" stroke-width="4" fill="none" stroke-linecap="round" opacity="0.85"/>')
        for t, lv in zip(angs, lvs):
            lx, ly = RX2 * math.cos(t), RY2 * math.sin(t)
            mx, my = (cx + lx) / 2 + (cy - ly) * 0.08, (cy + ly) / 2 - (cx - lx) * 0.08
            out.append(f'<path d="M{cx:.0f},{cy:.0f} Q{mx:.0f},{my:.0f} {lx:.0f},{ly:.0f}" stroke="{c}" stroke-width="1.8" fill="none" opacity="0.55"/>')
            right = math.cos(t) >= -0.05
            anchor = 'start' if right else 'end'
            tx = lx + (11 if right else -11)
            nodes.append(f'<circle cx="{lx:.0f}" cy="{ly:.0f}" r="6" fill="{c}"/>'
                         f'<text x="{tx:.0f}" y="{ly + 6:.0f}" text-anchor="{anchor}" class="mm-lt">{esc(lv)}</text>')
        w = tw(lab, 19) + 30
        nodes.append(f'<g><rect x="{cx - w / 2:.0f}" y="{cy - 20:.0f}" width="{w:.0f}" height="40" rx="20" fill="{c}"/>'
                     f'<text x="{cx:.0f}" y="{cy + 7:.0f}" text-anchor="middle" class="mm-ct">{ci + 1:02d} {esc(lab)}</text></g>')
    w = tw(name, 28) + 50
    nodes.append(f'<rect x="{-w / 2:.0f}" y="-32" width="{w:.0f}" height="64" rx="32" fill="{col}" class="mm-rootc"/>'
                 f'<text x="0" y="10" text-anchor="middle" class="mm-rt">{esc(name)}</text>')
    return ('<div class="mm-svg"><svg viewBox="-720 -350 1440 700" role="img" aria-label="' + esc(name) + ' 마인드맵">'
            + ''.join(out) + ''.join(nodes) + '</svg></div>')


mm = ['<div class="mm">']
for si, (name, page, col, flows) in enumerate(SUBJ):
    soup = BeautifulSoup(open(page, encoding='utf-8').read(), 'html.parser')
    PAL = PALS[name]
    secs = [sec for sec in soup.select('section.section-block') if sec.get('id') in flows]
    chs, detail = [], []
    for ci, sec in enumerate(secs):
        c = PAL[ci % len(PAL)]
        h2 = re.sub(r'^\d{1,2}\s+', '', txt(sec.find('h2')))
        lvs = []
        detail.append(f'<div class="mm-ch" style="--c:{c};"><div class="mm-ch-h"><span class="mm-no" style="background:{c};">{ci + 1:02d}</span>{esc(h2)}</div>')
        detail.append(f'<div class="mm-flow">🧭 {esc(flows[sec["id"]])}</div><div class="mm-leaves">')
        for card in sec.select('div.card'):
            if card.find_parent('div', class_='card') or 'exam-ana-card' in card.get('class', []):
                continue
            if card.get('class') and any('quiz' in x for x in card.get('class')):
                continue
            title, rx, kws = leaves(card)
            if not re.match(r'^\d', title):  # only numbered sub-topic cards (1-1., 2-3. ...)
                continue
            lvs.append(short(title, 13))
            kw = ''.join(f'<span class="mm-kw">{esc(k)}</span>' for k in kws)
            detail.append(f'<div class="mm-leaf"><div class="mm-leaf-t">{esc(clip(title, 46))}</div>'
                          + (f'<div class="mm-kws">{kw}</div>' if kw else '')
                          + (f'<div class="mm-rx">💊 {esc(clip(rx, 70))}</div>' if rx else '') + '</div>')
        detail.append('</div></div>')
        chs.append((short(h2, 10), c, lvs))
    strip = ' <span class="mm-arr">→</span> '.join(
        f'<span class="mm-step" style="border-color:{PAL[i % len(PAL)]};">{i + 1:02d} {esc(clip(re.split(r" · | — ", re.sub(r"^\d{1,2}\s+", "", txt(sec.find("h2"))))[0], 22))}</span>'
        for i, sec in enumerate(secs))
    mm.append(f'<div class="mm-subj {"sj-gyn" if name == "부인과" else "sj-obs"}">{radial(name, col, chs)}<div class="mm-strip">🧭 흐름 · {strip}</div>'
              f'<details class="mm-det"><summary>가지별 상세 (♥ 키워드 · 💊 처방)</summary>{"".join(detail)}</details></div>')
mm.append('</div>')


def body_of(path):
    h = open(path, encoding='utf-8').read()
    i = h.index('<div class="card-body">') + len('<div class="card-body">')
    return h[i:h.rindex('</div>')]


parts = ['<h1 class="cb-title">부인과 · 산과 핵심 정리본</h1>',
         '<div class="cb-sub">① 마인드맵으로 흐름 잡기 → ② 과목별 챕터 핵심 정리 · 기출 체크</div>',
         '<h2 class="cb-h">🗺️ 한눈에 보는 흐름</h2>', '\n'.join(mm),
         '<div class="sj sj-gyn"><h2 class="cb-h">부인과 — 챕터별 핵심 정리 · 기출 체크</h2>', body_of(bu_dump), '</div>',
         '<div class="sj sj-obs"><h2 class="cb-h">산과 — 챕터별 핵심 정리 · 기출 체크</h2>', body_of(san_dump), '</div>']
html = '\n'.join(parts)
plain = len(re.sub(r'<[^>]+>', '', html))
mins = plain // 550

link = ('<a class="subject-card" data-keywords="부인과 산과 핵심 정리본 마인드맵" data-status="ready" data-week="week1" href="./core_obgyn.html">'
        '<div class="card-top"><div class="card-top-left"><span class="card-idx">★</span><span class="slot-time">시험 직전</span></div>'
        '<span class="card-cat">🔒</span></div><h4 class="card-title">부인과 · 산과 핵심 정리본</h4>'
        '<div class="card-prof">마인드맵 + 챕터별 핵심 정리 · 기출 체크</div>'
        f'<div class="card-badges"><span class="meta-badge">약 {mins}분</span></div>'
        '<div class="card-footer"><span>정리본 열기</span><span>→</span></div></a>')

key = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=b'kmed-pv-salt-v1!', iterations=200000).derive(pw.encode())
for fn, obj in (('pv/core_obgyn.bin', {'html': html, 'title': '부인과 · 산과 핵심 정리본'}), ('pv/core_link.bin', {'html': link})):
    iv = os.urandom(12)
    open(fn, 'wb').write(iv + AESGCM(key).encrypt(iv, json.dumps(obj, ensure_ascii=False).encode(), None))
print('core chars', plain, f'~{mins}분', 'mindmap chars', len(re.sub(r'<[^>]+>', '', '\n'.join(mm))))
if len(sys.argv) > 3:
    open(sys.argv[3], 'w', encoding='utf-8').write(html)
