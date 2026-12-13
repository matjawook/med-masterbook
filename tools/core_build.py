"""Build the hidden combined core book for 부인과 + 산과 (pv/core_obgyn.bin) and its portal link (pv/core_link.bin).

The book opens with a mind map (subject -> chapter flow -> sub-topics with top-heart keywords and
key formulas), then the per-subject sub-topic summaries built by tools/sum_build.py --core
(💡 why -> 📌 what to memorise -> 🔎 exam checks). Reading notes live outside the repo.
Everything is AES-GCM encrypted with the shared pv key (KMED_PV_PW); nothing readable is committed.

usage: python -X utf8 tools/core_build.py <bu_core_dump.html> <san_core_dump.html> [plain_preview.html]
"""
import hashlib, json, os, re, sys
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


# --- OX concept check: one quiz block per sub-topic, text kept outside the repo (../kmed-private/core_ox_*.txt) ---
FORM = {}
for _s in SUBJ:
    for _h, _k in re.findall(r'([一-鿿]{3,9})\(([가-힣]{3,9})\)', open(_s[1], encoding='utf-8').read()):
        if len(_h) == len(_k) and _k[-1] in '탕산환음전단방' and _k != '이음전':
            FORM.setdefault(_k, {}).setdefault(_h, 0)
            FORM[_k][_h] += 1
FORM = {k: max(v, key=v.get) for k, v in FORM.items()}
FORM_RE = re.compile(r'(?<![가-힣(])(' + '|'.join(sorted(FORM, key=len, reverse=True)) + r')')
ox_total = {'O': 0, 'X': 0}


def ox_text(t):
    t = FORM_RE.sub(lambda m: f'{FORM[m[1]]}({m[1]})', t).replace('&', '&amp;').replace('<', '&lt;')
    return re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)


def okey(q):
    return hashlib.md5(q.encode()).hexdigest()[:8]


def with_ox(body, path):
    sets, cur = {}, None
    for ln in open(path, encoding='utf-8').read().splitlines():
        ln = ln.strip()
        if not ln or ln.startswith(';'):
            continue
        if ln.startswith('#'):
            cur = sets.setdefault(ln[1:], [])
            continue
        a, q, x = ln.split('|')
        assert a in 'OX' and q and x, ln
        cur.append((a, q, x))
    ids = re.findall(r'<section class="cc" data-id="([^"]+)">', body)
    if set(ids) != set(sets):
        sys.exit(f'{path}: sub-topics and OX sets differ: {set(ids) ^ set(sets)}')

    def add(m):
        its = sorted(sets[m[1]], key=lambda z: okey(z[1]))  # stable shuffle, so O/X does not alternate
        o = [f'<div class="ox-set"><div class="cc-h ox-h">✅ 개념 확인 OX <small class="ox-c">0 / {len(its)}</small><button type="button" class="ox-again">다시 풀기</button></div>']
        for i, (a, q, x) in enumerate(its, 1):
            ox_total[a] += 1
            o.append(f'<div class="ox" data-k="{okey(q)}" data-a="{a}"><div class="ox-q"><span class="ox-n">{i}</span><span>{ox_text(q)}</span></div>'
                     '<div class="ox-b"><button type="button" data-v="O" aria-label="맞다">O</button><button type="button" data-v="X" aria-label="틀리다">X</button></div>'
                     f'<div class="ox-x"><b>정답 {a}</b> {ox_text(x)}</div></div>')
        return m[0][:-len('</section>')] + ''.join(o) + '</div></section>'
    return re.sub(r'<section class="cc" data-id="([^"]+)">.*?</section>', add, body, flags=re.S)


bu_html = with_ox(body_of(bu_dump), '../kmed-private/core_ox_bu.txt')
san_html = with_ox(body_of(san_dump), '../kmed-private/core_ox_san.txt')
ox_n = sum(ox_total.values())


def with_toc(body, subj, anchor):
    """give chapters / sub-topics ids and return (body, its part of the jump menu)"""
    out, n = [f'<a class="toc-s" href="#{anchor}">{subj}</a>'], 0

    def add(m):
        nonlocal n
        if m[1] is not None:
            n += 1
            out.append(f'<a class="toc-c" href="#{anchor}-{n}">{m[1]}</a>')
            return f'<div class="cc-ch" id="{anchor}-{n}">{m[1]}</div>'
        t = re.sub('<[^>]+>', '', m[3])
        out.append(f'<a href="#{m[2]}"><span>{t}</span><small></small></a>')
        return f'<section class="cc" id="{m[2]}" data-n="{subj} {t.split(".")[0]}"><h3>{m[3]}</h3>'
    body = re.sub(r'<div class="cc-ch">(.*?)</div>|<section class="cc" data-id="([^"]+)"><h3>(.*?)</h3>', add, body)
    return body, '<div class="toc-col">' + ''.join(out) + '</div>'


bu_html, bu_toc = with_toc(bu_html, '부인과', 'cb-bu')
san_html, san_toc = with_toc(san_html, '산과', 'cb-san')

CSS = '''<style>
.cc, .cc-ch { scroll-margin-top: 60px; } .cb-nav { align-items: center; }
.cb-nav button { font: inherit; font-size: 0.84em; font-weight: 700; color: inherit; padding: 6px 13px; border-radius: 999px; background: var(--card); border: 1px solid var(--line); box-shadow: var(--shadow); cursor: pointer; }
.cb-nav button:hover { border-color: var(--accent); } .cb-nav .cb-open { background: var(--accent); border-color: var(--accent); color: #fff; } .cb-where:not(:empty)::before { content: " · "; } .cb-step { margin-left: auto; display: flex; gap: 6px; }
@media (prefers-color-scheme: dark) { .cb-nav .cb-open { color: #1a1714; } }
.toc { position: absolute; top: 100%; left: 0; right: 0; display: grid; grid-template-columns: 1fr 1fr; gap: 0 18px; max-height: min(74vh, 640px); overflow-y: auto; overscroll-behavior: contain; padding: 4px 14px 14px; background: var(--card); border: 1px solid var(--line); border-radius: 14px; box-shadow: 0 12px 32px rgba(0, 0, 0, 0.18); } .toc[hidden] { display: none; }
.cb-nav .toc a { display: flex; gap: 8px; justify-content: space-between; align-items: baseline; padding: 7px 8px; border: 0; border-radius: 8px; background: none; box-shadow: none; font-size: 0.86em; font-weight: 500; line-height: 1.45; }
.cb-nav .toc a:hover, .cb-nav .toc a.cur { background: var(--accent-soft); color: var(--accent); } .cb-nav .toc a.cur { font-weight: 700; }
.cb-nav .toc a.toc-s { position: sticky; top: -4px; background: var(--card); font-size: 1em; font-weight: 800; color: var(--accent); border-bottom: 2px solid var(--line); border-radius: 0; padding: 10px 8px 7px; }
.cb-nav .toc a.toc-c { margin-top: 8px; font-weight: 800; background: var(--soft); } .toc small { flex: none; color: var(--muted); font-size: 0.88em; } .toc small.full { color: #2b8a3e; font-weight: 700; } .toc small.full::before { content: "✓ "; }
@media (max-width: 620px) { .toc { grid-template-columns: 1fr; max-height: 72vh; } .cb-nav > a { display: none; } .cb-nav .toc a { padding: 9px 8px; } }
.ox-set { margin-top: 14px; border: 1px solid var(--line); border-radius: 12px; background: var(--card); padding: 2px 14px 6px; }
.ox-h { display: flex; align-items: center; gap: 8px; } .ox-again { margin-left: auto; font: inherit; font-size: 0.86em; font-weight: 600; color: var(--muted); background: none; border: 0; padding: 6px 2px; cursor: pointer; text-decoration: underline; }
.ox { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; align-items: center; padding: 10px 0; border-top: 1px solid var(--line); }
.ox-q { display: flex; gap: 8px; line-height: 1.6; word-break: keep-all; overflow-wrap: anywhere; } .ox-n { color: var(--muted); font-size: 0.85em; min-width: 1.1em; padding-top: 0.15em; }
.ox-b { display: flex; gap: 6px; } .ox-b button { width: 44px; height: 40px; border-radius: 10px; border: 1px solid var(--line); background: var(--soft); color: var(--fg); font: inherit; font-weight: 800; cursor: pointer; }
.ox-b button:hover { border-color: var(--accent); } .ox.done .ox-b button { cursor: default; opacity: 0.45; }
.ox.done .ox-b button.hit { opacity: 1; background: #2b8a3e; border-color: #2b8a3e; color: #fff; } .ox.bad .ox-b button.miss { opacity: 1; background: #c92a2a; border-color: #c92a2a; color: #fff; }
.ox-x { display: none; grid-column: 1 / -1; background: var(--soft); border-radius: 8px; padding: 7px 11px; font-size: 0.93em; line-height: 1.6; word-break: keep-all; } .ox.done .ox-x { display: block; }
.ox-x > b { margin-right: 5px; color: #2b8a3e; } .ox.bad .ox-x > b { color: #e03131; }
.ox-bar { display: flex; flex-wrap: wrap; align-items: center; gap: 8px 10px; margin: 0 0 14px; padding: 10px 14px; border: 1px solid var(--line); border-radius: 12px; background: var(--card); font-size: 0.92em; }
.ox-bar button { font: inherit; font-size: 0.92em; font-weight: 700; color: var(--fg); background: var(--soft); border: 1px solid var(--line); border-radius: 8px; padding: 7px 11px; cursor: pointer; } .ox-bar button.on { background: var(--accent); border-color: var(--accent); color: #fff; }
.ox-sum { margin-right: auto; font-weight: 700; }
#pv-core.ox-only .cc-why, #pv-core.ox-only .cc > .cc-h, #pv-core.ox-only .cc > .table-wrap, #pv-core.ox-only .sj > *:not(.cc):not(.cc-ch):not(h2), #pv-core.ox-only .ox-off { display: none; }
#pv-core.ox-redo .ox:not(.redo), #pv-core.ox-redo .cc:not(:has(.redo)), #pv-core.ox-redo .cc-ch, #pv-core.ox-redo .ox-again { display: none; }
@media (max-width: 520px) { .ox { grid-template-columns: 1fr; } .ox-b { justify-content: flex-end; } .ox-b button { width: 64px; } .ox-sum { flex: 1 0 100%; } }
.cc-ch { margin: 34px 0 10px; padding: 8px 14px; border-radius: 10px; background: var(--accent); color: #fff; font-weight: 800; font-size: 1.06em; line-height: 1.45; }
@media (prefers-color-scheme: dark) { .cc-ch { color: #1a1714; } }
.cc { margin: 26px 0 34px; }
.cc h3 { margin: 0 0 10px; font-size: 1.06em; line-height: 1.45; letter-spacing: -0.02em; padding-left: 11px; border-left: 4px solid var(--accent); }
.cc-why { background: var(--accent-soft); border-radius: 12px; padding: 12px 15px; margin: 0 0 12px; font-size: 0.96em; }
.cc-why::before { content: "💡 이해하기"; display: block; font-weight: 800; font-size: 0.88em; color: var(--accent); margin-bottom: 4px; }
.cc-flow::before { content: "🧭 이 장을 읽는 법"; }
.cc-why p { margin: 0 0 7px; } .cc-why p:last-child { margin-bottom: 0; }
.cc-key { width: 100%; border-collapse: collapse; margin-top: 8px; font-size: 0.96em; }
.cc-key th, .cc-key td { text-align: left; vertical-align: top; padding: 5px 8px 5px 0; border-top: 1px dashed var(--line); line-height: 1.55; }
.cc-key th { width: 31%; font-weight: 700; }
.cc-h { font-weight: 800; font-size: 0.88em; color: var(--accent); margin: 12px 0 6px; } .cc-h small { color: var(--muted); font-weight: 500; }
.cc-t > tbody > tr > th { width: 27%; font-size: 0.92em; line-height: 1.45; word-break: keep-all; }
.cc-t > tbody > tr > th.cc-in { padding-left: 20px; font-weight: 600; }
.tbl td.cc-g { background: var(--soft); font-weight: 700; font-size: 0.92em; padding: 6px 12px; }
.cc-l + .cc-l { margin-top: 3px; } .cc-l > b { display: inline-block; font-size: 0.8em; font-weight: 700; color: var(--accent); background: var(--accent-soft); border-radius: 5px; padding: 0 6px; margin-right: 6px; }
.cc-tip { margin-top: 4px; font-size: 0.88em; color: var(--muted); }
.cc-e + .cc-e { margin-top: 6px; } .cc-s { padding-left: 14px; color: var(--muted); } .cc-lb { color: var(--accent); margin-right: 4px; }
.cc-sw { display: inline-flex; align-items: center; gap: 7px; margin: 0 0 12px; font-size: 0.88em; font-weight: 700; cursor: pointer; }
.cc-fc { margin: 0 0 14px; font-size: 0.92em; font-weight: 700; } .cc-fc a { color: var(--accent); }
.cc-sw input { width: 17px; height: 17px; accent-color: var(--accent); }
#pv-core:has(#cc-min:checked) .cc-why { display: none; }
@media (max-width: 520px) { .cc-key th, .cc-key td { display: block; width: auto; } .cc-key td { border-top: 0; padding-top: 0; } }
</style>'''
parts = [CSS, '<h1 class="cb-title">부인과 · 산과 핵심 정리본</h1>',
         '<div class="cb-sub">① 마인드맵으로 흐름 잡기 → ② 소단원마다 💡 이해하기 → 📌 외울 것 → 🔎 기출 체크 → ✅ OX 순으로 읽기. ♥는 RC야마 강조, ⚠️는 실제 오답 선지다.</div>',
         '<nav class="cb-nav" aria-label="챕터 이동"><button type="button" class="cb-open" data-nav="open" aria-expanded="false">📑 챕터 이동<span class="cb-where"></span></button>'
         '<a href="#cb-map">한눈에 보기</a><a href="#cb-bu">부인과</a><a href="#cb-san">산과</a>'
         '<span class="cb-step"><button type="button" data-nav="prev" aria-label="이전 소단원">◀</button><button type="button" data-nav="next" aria-label="다음 소단원">▶</button></span>'
         f'<div class="toc" hidden>{bu_toc}{san_toc}</div></nav>',
         '<label class="cc-sw"><input type="checkbox" id="cc-min"/>설명 숨기고 외울 것만 보기 (두 번째 볼 때)</label>',
         '<p class="cc-fc"><a href="./산과_기말핵심_기출마스터북.html#san-fc">🃏 산과 탕치기 플래시카드 열기 →</a></p>',
         f'<div class="ox-bar"><span class="ox-sum">✅ OX <span data-ox="sum">0 / {ox_n}</span></span>'
         '<button type="button" data-ox="only">OX만 풀기</button><button type="button" data-ox="redo">틀린 문제만 다시</button><button type="button" data-ox="reset">기록 지우기</button></div>',
         '<h2 class="cb-h ox-off" id="cb-map">🗺️ 한눈에 보는 흐름</h2>', '<div class="ox-off">' + '\n'.join(mm) + '</div>',
         '<div class="sj sj-gyn"><h2 class="cb-h" id="cb-bu">부인과 — 소단원별 이해 · 핵심 · 기출</h2>', bu_html, '</div>',
         '<div class="sj sj-obs"><h2 class="cb-h" id="cb-san">산과 — 소단원별 이해 · 핵심 · 기출</h2>', san_html, '</div>']
html = '\n'.join(parts)


def chars(drop):
    d = BeautifulSoup(html, 'html.parser')
    for x in d.select(drop):
        x.decompose()
    return len(d.get_text())


# the hangul reading line repeats the hanja line above it, so it is not counted
DUP = 'style, .cb-nav, .ox-set, .ox-bar, div[style*="dashed #ccc"]'
plain = chars(DUP)
mins, quick = plain // 550, chars(DUP + ', .cc-why') // 550

link = ('<a class="subject-card" data-keywords="부인과 산과 핵심 정리본 마인드맵" data-status="ready" data-week="week1" href="./core_obgyn.html">'
        '<div class="card-top"><div class="card-top-left"><span class="card-idx">★</span><span class="slot-time">시험 직전</span></div>'
        '<span class="card-cat">🔒</span></div><h4 class="card-title">부인과 · 산과 핵심 정리본</h4>'
        '<div class="card-prof">마인드맵 + 소단원별 이해 · 핵심 · 기출</div>'
        f'<div class="card-badges"><span class="meta-badge">약 {mins}분 · 설명 숨기면 {quick}분</span><span class="meta-badge">OX {ox_n}문제</span></div>'
        '<div class="card-footer"><span>정리본 열기</span><span>→</span></div></a>')

key = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=b'kmed-pv-salt-v1!', iterations=200000).derive(pw.encode())
for fn, obj in (('pv/core_obgyn.bin', {'html': html, 'title': '부인과 · 산과 핵심 정리본'}), ('pv/core_link.bin', {'html': link})):
    iv = os.urandom(12)
    open(fn, 'wb').write(iv + AESGCM(key).encrypt(iv, json.dumps(obj, ensure_ascii=False).encode(), None))
print('core chars', plain, f'~{mins}분 / {quick}분', 'ox', ox_total, 'mindmap chars', len(re.sub(r'<[^>]+>', '', '\n'.join(mm))))
if len(sys.argv) > 3:
    open(sys.argv[3], 'w', encoding='utf-8').write(html)
