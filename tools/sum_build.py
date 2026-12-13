"""Build the password-locked exam-room summary (pv/sum_<code>.bin) for one subject page.

For each chapter section it collects the RC yama rows with the most hearts and the
per-chapter exam-analysis cards (core / differential / trap), renders them as tables,
and encrypts the HTML with the same AES-GCM + PBKDF2 scheme as tools/pv_build.py.
The password comes from KMED_PV_PW and is never stored in the repo.

usage: python -X utf8 tools/sum_build.py <page.html> <code> [--budget 14000] [--dump out.html]
"""
import argparse, json, os, re, sys
from bs4 import BeautifulSoup
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

ap = argparse.ArgumentParser()
ap.add_argument('page'); ap.add_argument('code')
ap.add_argument('--budget', type=int, default=12500)
ap.add_argument('--dump', default='')
a = ap.parse_args()
pw = os.environ.get('KMED_PV_PW', '')
if not pw and not a.dump:
    sys.exit('KMED_PV_PW required')

soup = BeautifulSoup(open(a.page, encoding='utf-8').read(), 'html.parser')
SKIP = ('sec-rxsummary', 'sec-rxindex', 'pv-sum')

def txt(e):
    return ' '.join(e.get_text(' ').split())

def hearts(e):
    runs = [len(r) for r in re.findall('♥+', e.get_text())]
    return min(max(runs), 3) if runs else 0

def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

def clip(s, n):
    return s if len(s) <= n else s[:n - 1].rstrip() + '…'

chapters = []
for sec in soup.select('section.section-block'):
    sid = sec.get('id', '')
    if sid in SKIP:
        continue
    h2 = sec.find('h2')
    title = re.sub(r'\s*\(\d+문항\)\s*$', '', txt(h2)) if h2 else sid
    title = re.sub(r'^\d{1,2}\s+', '', title)
    rows = []
    for tr in sec.select('tr'):
        if tr.find_parent(class_=re.compile(r'exam-ana-card|quiz-card|quiz-feedback')):
            continue
        if tr.find_parent('table', class_='exp-tbl'):
            continue
        cells = tr.find_all(['th', 'td'], recursive=False)
        if len(cells) < 2:
            continue
        val = cells[-1]
        if val.find('table'):
            continue  # parent row of a sub-table: its sub rows are picked up separately
        h = hearts(tr)
        if not h and not tr.find('strong'):
            continue
        lab = txt(cells[0]).replace('♥', '').strip()
        par = ''
        ptr = tr.find_parent('td')
        if ptr and ptr.parent and ptr.parent.name == 'tr':
            pc = ptr.parent.find_all(['th', 'td'], recursive=False)
            if pc and pc[0] is not ptr:
                pl = txt(pc[0]).replace('♥', '').strip()
                if pl and pl != lab:
                    par = clip(pl, 40)
        for m in val.select('.mly-inl, .pv-mly'):
            m.decompose()
        v = txt(val).replace('♥', '').strip()
        v = re.sub(r'\s+([,.·)])', r'\1', v)
        if len(v) < 6:
            continue
        rows.append({'h': h, 'p': par, 'lab': clip(lab, 30), 'v': clip(v, 170)})
    anas = []
    for card in sec.select('.exam-ana-card'):
        hd = card.select_one('.card-header span')
        tag = card.select_one('.tag-exam')
        tds = card.select('table.ana-tbl td')
        if len(tds) < 3:
            continue
        anas.append({'t': txt(hd).replace('🔎 기출분석 · ', ''), 'tag': txt(tag) if tag else '',
                     'c': [td.decode_contents() for td in tds[:3]]})
    if rows or anas:
        chapters.append({'title': title, 'rows': rows, 'anas': anas})

ana_len = sum(len(re.sub('<[^>]+>', '', c)) for ch in chapters for x in ch['anas'] for c in x['c'])
room = max(4000, a.budget - ana_len)
allrows = [(ci, ri, r) for ci, ch in enumerate(chapters) for ri, r in enumerate(ch['rows'])]
# fill the budget by heart count: 3 > 2 > 1 > bold-only rows (h=0)
cand = sorted(allrows, key=lambda x: (-x[2]['h'], x[0], x[1]))
sel, used = set(), 0
for ci, ri, r in cand:
    L = len(r['lab']) + len(r['v']) + len(r['p']) // 3
    if used + L > room:
        continue
    sel.add((ci, ri)); used += L

TH = '<th style="width:27%;font-size:0.88em;word-break:keep-all;line-height:1.35;">'
GRP = '<tr><td colspan="2" style="background:rgba(214,120,40,0.13);font-weight:800;font-size:0.92em;padding:5px 8px;">'
HD = '<tr><td colspan="2" style="background:rgba(214,120,40,0.28);font-weight:800;padding:6px 8px;">'

def items(c):
    res = []
    for part in re.split(r'<br\s*/?>', c):
        part = part.strip()
        sub = part.startswith('↳')
        part = part.lstrip('↳').strip()
        if not part:
            continue
        m = re.match(r'^<strong>([^<]{1,40})</strong>\s*[:：]\s*(.+)$', part, re.S)
        if m:
            res.append((m.group(1), m.group(2), sub)); continue
        for i, sen in enumerate(x for x in re.split(r'(?<=다\.)\s+', part) if x.strip()):
            res.append((None, sen, sub and i == 0))
    return res

HJ = re.compile(r'([\u3400-\u9fff]+)\(([가-힣·\s]+)\)')

def hj2(t):
    # many hanja: hanja-only line on top, hangul reading line below (like 심계 .hj2-h/.hj2-k)
    if len(HJ.findall(t)) < 3:
        return t
    return (f'<div style="line-height:1.5;">{HJ.sub(r"\1", t)}</div>'
            f'<div style="color:#666;font-size:0.92em;line-height:1.45;margin-top:2px;padding-top:2px;border-top:1px dashed #ccc;">{HJ.sub(r"\2", t)}</div>')

def hs(h):
    return f'<span style="color:#d9363e;letter-spacing:-2px;">{"♥" * h}</span> ' if h else ''

out = []
out.append('<div class="table-wrap"><table class="tbl"><tbody><tr>' + TH + '읽는 법</th><td>'
           '챕터마다 <strong>📌 핵심 정리</strong>(RC야마 ♥ 많은 순)를 훑고 <strong>🔎 기출 체크</strong>(🎯 핵심 · ⚖️ 감별 · ⚠️ 함정)를 확인한다. '
           '⚠️ 줄은 실제 오답 선지로 나온 문장이다.</td></tr></tbody></table></div>')
for ci, ch in enumerate(chapters):
    rs = [r for ri, r in enumerate(ch['rows']) if (ci, ri) in sel]
    if not rs and not ch['anas']:
        continue
    out.append(f'<div style="font-weight:800;margin:16px 0 6px;font-size:1.02em;">{ci + 1:02d} · {esc(ch["title"])}</div>')
    out.append('<div class="table-wrap"><table class="tbl"><tbody>')
    if rs:
        out.append(HD + '📌 핵심 정리</td></tr>')
        cur = None
        for r in rs:
            if r['p'] != cur:
                cur = r['p']
                if cur:
                    out.append(GRP + esc(cur) + '</td></tr>')
            lab = esc(r['lab'].replace('🔥', '').strip())
            ind = 'padding-left:16px;' if cur else ''
            out.append(f'<tr><th style="width:27%;font-size:0.88em;word-break:keep-all;line-height:1.35;{ind}">{hs(r["h"])}{lab}</th><td>{hj2(esc(r["v"]))}</td></tr>')
    for x in ch['anas']:
        meta = ' · '.join(t for t in (x['t'], x['tag']) if t)
        out.append(HD + '🔎 기출 체크' + (f' <span style="font-weight:400;font-size:0.88em;">— {esc(meta)}</span>' if meta else '') + '</td></tr>')
        for k, c in zip(('🎯 핵심', '⚖️ 감별', '⚠️ 함정'), x['c']):
            its = items(c) or [(None, c, False)]
            for i, (lb, body, sub) in enumerate(its):
                th = (f'<th rowspan="{len(its)}" style="width:20%;font-size:0.88em;word-break:keep-all;vertical-align:top;">{k}</th>' if i == 0 else '')
                body = hj2(body)
                if lb:
                    cell = f'<strong style="color:#b4530f;">{lb}</strong><br/>{body}'
                else:
                    cell = (('↳ ' if sub else '• ') + body) if not body.startswith('<div') else body
                st = ' style="padding-left:18px;"' if sub else ''
                out.append(f'<tr>{th}<td{st}>{cell}</td></tr>')
    out.append('</tbody></table></div>')
html = '\n'.join(out)
plain = len(re.sub(r'<[^>]+>', '', html))
html = ('<div class="card-header" style="background:rgba(245,158,11,0.12);"><span>🔒 시험장 최종 점검 — 챕터별 핵심 정리 · 기출 체크 '
        f'(약 {plain // 550}분)</span></div><div class="card-body">' + html + '</div>')
print(a.code, 'chapters', len(chapters), 'yama rows', len(sel), 'ana', sum(len(c['anas']) for c in chapters),
      'chars', plain, f'~{plain // 550}분')
if a.dump:
    open(a.dump, 'w', encoding='utf-8').write(html)
if pw:
    key = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=b'kmed-pv-salt-v1!', iterations=200000).derive(pw.encode())
    iv = os.urandom(12)
    ct = AESGCM(key).encrypt(iv, json.dumps({'html': html}, ensure_ascii=False).encode(), None)
    os.makedirs('pv', exist_ok=True)
    open(f'pv/sum_{a.code}.bin', 'wb').write(iv + ct)
    print('wrote', f'pv/sum_{a.code}.bin', (len(ct) + 12) // 1024, 'KB')
