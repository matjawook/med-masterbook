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
    runs = [len(s.get_text().strip()) for s in e.select('.rc-h') if set(s.get_text().strip()) == {'♥'}]
    return max(runs) if runs else 0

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
        if not h:
            continue
        lab = txt(cells[0]).replace('♥', '').strip()
        ptr = tr.find_parent('td')
        if ptr and ptr.parent and ptr.parent.name == 'tr':
            pc = ptr.parent.find_all(['th', 'td'], recursive=False)
            if pc and pc[0] is not ptr:
                pl = txt(pc[0]).replace('♥', '').strip()
                if pl and pl != lab:
                    lab = clip(pl, 24) + ' · ' + lab
        for m in val.select('.mly-inl, .pv-mly'):
            m.decompose()
        v = txt(val).replace('♥', '').strip()
        v = re.sub(r'\s+([,.·)])', r'\1', v)
        if len(v) < 6:
            continue
        rows.append({'h': h, 'lab': clip(lab, 40), 'v': clip(v, 170)})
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
def pick(th):
    cand = sorted([x for x in allrows if x[2]['h'] >= th], key=lambda x: (-x[2]['h'], x[0], x[1]))
    got, n = set(), 0
    for ci, ri, r in cand:
        L = len(r['lab']) + len(r['v'])
        if n + L > room:
            continue
        got.add((ci, ri)); n += L
    return got, n
sel, used = pick(2)
if used < room * 0.5:
    sel, used = pick(1)

H = '<span class="rc-h">♥</span>'
out = []
out.append('<div class="table-wrap"><table class="tbl"><tbody><tr><th style="width:18%;">읽는 법</th><td>'
           '챕터마다 <strong>① 핵심 정리</strong>(RC야마 ♥ 많은 순)를 훑고 <strong>② 기출 체크</strong>(🎯 핵심 · ⚖️ 감별 · ⚠️ 함정)를 확인한다. '
           '⚠️ 줄은 실제 오답 선지로 나온 문장이다.</td></tr></tbody></table></div>')
for ci, ch in enumerate(chapters):
    rs = [r for ri, r in enumerate(ch['rows']) if (ci, ri) in sel]
    if not rs and not ch['anas']:
        continue
    out.append(f'<div style="font-weight:800;margin:16px 0 6px;font-size:1.02em;">{ci + 1:02d} · {esc(ch["title"])}</div>')
    out.append('<div class="table-wrap"><table class="tbl"><tbody>')
    if rs:
        sub = ''.join(f'<tr><th class="sub-k">{"♥" * min(r["h"], 3)} {esc(r["lab"])}</th><td class="sub-v">{esc(r["v"])}</td></tr>' for r in rs)
        out.append(f'<tr><th style="width:15%;">핵심 정리</th><td class="has-sub-tbl"><table class="sub-tbl"><tbody>{sub}</tbody></table></td></tr>')
    for x in ch['anas']:
        sub = (f'<tr><th class="sub-k">🎯 핵심</th><td class="sub-v">{x["c"][0]}</td></tr>'
               f'<tr><th class="sub-k">⚖️ 감별</th><td class="sub-v">{x["c"][1]}</td></tr>'
               f'<tr><th class="sub-k">⚠️ 함정</th><td class="sub-v">{x["c"][2]}</td></tr>')
        out.append(f'<tr><th style="width:15%;">기출 체크<div style="font-weight:400;font-size:0.86em;margin-top:4px;">{esc(x["t"])}<br/>{esc(x["tag"])}</div></th>'
                   f'<td class="has-sub-tbl"><table class="sub-tbl"><tbody>{sub}</tbody></table></td></tr>')
    out.append('</tbody></table></div>')
html = '\n'.join(out)
plain = len(re.sub(r'<[^>]+>', '', html))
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
