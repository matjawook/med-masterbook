"""Build the password-locked exam-room summary (pv/sum_<code>.bin) for one subject page.

For each chapter section it collects the RC yama rows with the most hearts and the
per-chapter exam-analysis cards (core / differential / trap), renders them as tables,
and encrypts the HTML with the same AES-GCM + PBKDF2 scheme as tools/pv_build.py.
The password comes from KMED_PV_PW and is never stored in the repo.

usage: python -X utf8 tools/sum_build.py <page.html> <code> [--budget 14000] [--dump out.html] [--core notes.json]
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
ap.add_argument('--mly', default='', help='private mnemonic json (outside the repo) shown under matching formula rows; output stays encrypted')
ap.add_argument('--rx', action='store_true', help='append a formula-drill card (변증 → 치법 → 처방) under the summary')
ap.add_argument('--core', default='', help='private notes json (outside the repo): dump a per-sub-topic layout for tools/core_build.py; never writes pv/')
ap.add_argument('--secs', default='', help='regex: only these section ids (a core book part)')
a = ap.parse_args()
NOTES = json.load(open(a.core, encoding='utf-8')) if a.core else {}
OFF = NOTES.pop('_skip', [])  # card ids left out of the core book
pw = '' if a.core else os.environ.get('KMED_PV_PW', '')
if a.core and not a.dump:
    sys.exit('--core needs --dump')
if not pw and not a.dump and not os.path.exists(f'pv/sum_{a.code}.json'):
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
    if sid in SKIP or (a.secs and not re.fullmatch(a.secs, sid)):
        continue
    for x in OFF:
        for c in sec.select(f'#{x}, #ana-card-{x}, #ana-{x}, #subquiz-{x}'):
            c.decompose()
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
        par, top = '', None
        ptr = tr.find_parent('td')
        if ptr and ptr.parent and ptr.parent.name == 'tr':
            top = ptr.parent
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
        rows.append({'tr': tr, 'top': top, 'h': h, 'p': par, 'lab': clip(lab, 30), 'v': clip(v, 170)})
    anas = []
    for card in sec.select('.exam-ana-card'):
        hd = card.select_one('.card-header span')
        tag = card.select_one('.tag-exam')
        tds = card.select('table.ana-tbl td')
        if len(tds) < 3:
            continue
        anas.append({'id': card.get('id', '').replace('ana-', '', 1), 't': txt(hd).replace('🔎 기출분석 · ', ''), 'tag': txt(tag) if tag else '',
                     'c': [td.decode_contents() for td in tds[:3]]})
    if rows or anas:
        chapters.append({'id': sid, 'sec': sec, 'title': title, 'rows': rows, 'anas': anas})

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
        sens = []
        for x in re.split(r'(?<=다\.)\s+', part):
            if sens and sens[-1].count('(') > sens[-1].count(')'):
                sens[-1] += ' ' + x
            elif x.strip():
                sens.append(x)
        for i, sen in enumerate(sens):
            res.append((None, sen, sub and i == 0))
    return res

HJ = re.compile(r'([\u3400-\u9fff\uf900-\ufaff][\u3400-\u9fff\uf900-\ufaff·、,+\s]*)\(([가-힣][가-힣·、,+\s]*)\)')

def hj_run(m, g):
    # a reading may cover a joined run, 荊芥·防風(가 형개·방풍): take as many hanja as it has syllables
    run, rd = m.group(1), m.group(2)
    need, k = len(re.findall('[가-힣]', rd)), len(run)
    while k and need:
        k -= 1
        need -= '\u3400' <= run[k] <= '\u9fff' or '\uf900' <= run[k] <= '\ufaff'
    return run[:k] + (run[k:] if g == 1 else rd)

def hj2(t):
    # many hanja: hanja-only line on top, hangul reading line below (like 심계 .hj2-h/.hj2-k)
    if len(HJ.findall(t)) < 3:
        return t
    i = t.rfind('🐴')
    if i > 0 and t.count('🐴') == 1 and '<' not in t[i:] and t[:i].count('<strong>') == t[:i].count('</strong>'):
        return hj2(t[:i].rstrip()) + f'<div class="cc-my">{t[i:]}</div>'  # the mnemonic once, not in both lines
    return (f'<div style="line-height:1.5;">{HJ.sub(lambda m: hj_run(m, 1), t)}</div>'
            f'<div style="color:#666;font-size:0.92em;line-height:1.45;margin-top:2px;padding-top:2px;border-top:1px dashed #ccc;">{HJ.sub(lambda m: hj_run(m, 2), t)}</div>')

def hs(h):
    return f'<span style="color:#d9363e;letter-spacing:-2px;">{"♥" * h}</span> ' if h else ''

def core_html():
    """Per-sub-topic layout for the combined core book: 💡 why (private notes) -> 📌 selected rows -> 🔎 exam checks.

    Same selected rows as the plain summary, but every row keeps its disease / pattern name and its column headings.
    """
    notes = NOTES
    used, res = set(), []

    def md(t):
        return re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', esc(t))

    def fix(v):
        for x, y in notes.get('_fix', []):
            if x in v:
                v = v.replace(x, y); used.add(x)
        return v

    def rich(c, bold_only=False):
        c = BeautifulSoup(str(c), 'html.parser')
        tips = []
        for m in c.select('.mly-inl, .pv-mly'):  # left out of the plain summary too
            m.decompose()
        for m in c.select('.inline-mly'):
            tips.append(txt(m).replace('🐴', '').strip()); m.decompose()
        if bold_only:
            b = [txt(x).replace('♥', '').strip(' ·,') for x in c.find_all('strong') if not x.find_parent('strong')]
            b = [x for x in dict.fromkeys(b) if len(x) > 1]
            if len(''.join(b)) >= 12:  # a lone keyword says too little: fall back to the full line
                return esc(' · '.join(b)), tips
        for t in c.select('table tr'):  # a table inside the cell: one line per row, its name first
            t.insert_before('\ue002')
            if len(cells(t)) > 1:
                cells(t)[0].append('\ue003')
            for x in cells(t)[1:-1]:
                x.append(' /')
        for x in c.find_all('strong'):
            x.insert_before('\ue000'); x.insert_after('\ue001')
        v = esc(txt(c).replace('♥', '').replace('🔥', '').strip())
        v = re.sub(r'\ue000\s*', '<strong>', v); v = re.sub(r'\s*\ue001', '</strong>', v)
        v = v.replace('<strong></strong>', '')
        v = re.sub(r'\s+((?:</strong>)?[,.)])', r'\1', v)
        v = re.sub(r'^(\s*<br/>)+', '', re.sub(r'\s*\ue002\s*', '<br/>', re.sub(r'\s*\ue003', ' —', v)))
        return fix(re.sub(r'\(\s*\)|^치법: ', '', re.sub(r'\(\s+', '(', v))), tips

    def cells(tr):
        return tr.find_all(['th', 'td'], recursive=False)

    def grid(tb):
        """rows of a table with rowspans filled in: {id(tr): [(cell, carried?), ...]}"""
        g, carry = {}, {}
        for tr in tb.select(':scope > tbody > tr'):
            cs, full, col = cells(tr), [], 0
            while cs or col in carry:
                if col in carry:
                    c, left = carry[col]
                    full.append((c, True))
                    if left > 1:
                        carry[col] = (c, left - 1)
                    else:
                        del carry[col]
                else:
                    c = cs.pop(0); full.append((c, False))
                    if int(c.get('rowspan', 1) or 1) > 1:
                        carry[col] = (c, int(c['rowspan']) - 1)
                col += 1
            g[id(tr)] = full
        return g

    def name(c):
        c = BeautifulSoup(str(c), 'html.parser')
        for m in c.select('.mly-inl, .pv-mly, .inline-mly'):
            m.decompose()
        t = re.sub(r'\s*·?\s*\d차 Q\d+(?: 출제)?', '', re.sub('[♥🔥★]', '', txt(c)))
        return re.sub(r'\s+([,.)])', r'\1', re.sub(r'\(\s*(?:·\s*)?', '(', re.sub(r'\s*\(\s*\)', '', t))).strip()

    def row(lab, h, body, tips=(), ind=False):
        t = ''.join(f'<div class="cc-tip">🐴 {esc(x)}</div>' for x in dict.fromkeys(tips) if x)
        return f'<tr><th{" class=cc-in" if ind else ""}>{hs(h)}{esc(lab)}</th><td>{body}{t}</td></tr>'

    def group(tr):
        """the group row a two-cell row sits under (a one-cell list in between closes the group)"""
        for n in tr.find_previous_siblings('tr'):
            if 'grp' in (n.get('class') or []):
                return n
            if len(cells(n)) == 1 or (n.select_one('.sub-tbl') and not re.match('[①-⑩]', name(cells(n)[0]))):
                return None
        return None

    def block(card, rs):
        """rs = selected rows of one card, in page order; hearted ①②③ lists (one-cell rows under a group row) come along"""
        o, done, cur, last = [], set(), None, None
        by = {id(r['tr']): r for r in rs}
        heads = {}
        for tb in card.select('table'):
            if not tb.find_parent('td'):
                heads[id(tb)] = [txt(x).replace('♥', '').strip() for x in tb.select(':scope > thead th')]
        # a pattern table is shown whole: half of its rows cannot be told apart from each other
        picked = {id(tb): tb for r in rs for tb in [(r['top'] or r['tr']).find_parent('table')]}
        whole = {k for k, v in heads.items() if v and '처방' in v[-1]}
        whole |= {k for k, tb in picked.items() if re.search('변증|병기', ' '.join(heads.get(k, []))) or len(tb.select(':scope > tbody > tr')) <= 5}
        whole = {k for k in whole if len(heads.get(k, [])) >= 3}
        for tr in card.select('tr'):
            if tr.parent.name == 'thead':
                continue
            if 'grp' in (tr.get('class') or []):
                ls = []
                for n in tr.find_next_siblings('tr'):
                    if len(cells(n)) != 1 or 'grp' in (n.get('class') or []):
                        break
                    ls.append(n)
                if ls and any(hearts(n) for n in ls):
                    vs = [rich(cells(n)[0])[0] for n in ls]
                    o.append(row(name(cells(tr)[0]), max(hearts(n) for n in ls), ''.join(f'<div class="cc-l">{v}</div>' for v in vs), rich(cells(tr)[0])[1]))
                    cur = None
                continue
            r = by.get(id(tr))
            if not r and not (id(tr.parent.parent) in whole and len(cells(tr)) > 1):
                continue
            top = (r and r['top']) or tr
            tb = top.find_parent('table')
            g = grid(tb).get(id(top), [(c, False) for c in cells(top)])
            hd = heads.get(id(tb), [])
            if len(hd) != len(g):
                hd = [''] * len(g)
            if len(g) >= 3:  # pattern / comparison table: show the whole line with its column names
                if id(top) in done:
                    continue
                done.add(id(top))
                if tb is not last and not re.fullmatch(r'(세부 )?변증|질환|구분|시기|병기|원충·기생충|.*[(].*유사 조직.*', hd[0]) and hd[0]:
                    o.append(f'<tr><td colspan="2" class="cc-g">{esc(re.sub("[★🔥]", "", hd[0]).strip())}</td></tr>')
                last = tb
                labs = [g[0][0]]
                if (len(g) > 3 and ('변증' in hd[1] or '구분' in hd[1])) or hd[1].startswith('세부 변증'):
                    labs = [g[0][0], g[1][0]]
                lab = fix(('침구 · ' if '주혈' in hd else '') + ' · '.join(name(x) for x in labs))
                lines, tips = [], []
                for (c, _), hh in list(zip(g, hd))[len(labs):]:
                    sub = [t for t in c.select('.sub-tbl tr')]
                    if sub:
                        for t in sub:
                            k, v = cells(t)[0], cells(t)[-1]
                            kn = txt(k).replace('♥', '').strip() if k is not v else '증상' if '증상' in hh else ''
                            if '舌' in kn or (k is v and re.match('[舌脣]', txt(v))):
                                continue
                            if '증상' in kn:
                                vv, tp = rich(v, bold_only=True); lines.append(('증상', vv))
                            else:
                                vv, tp = rich(v); lines.append((kn, vv))
                            tips += tp
                        continue
                    vv, tp = rich(c); tips += tp
                    if not re.sub(r'<[^>]+>|[—\s-]', '', vv) or hh.startswith('舌脈'):
                        continue
                    sh = '치법' if hh.startswith('치법') else '처방' if hh.endswith('처방') else '증상' if '증상' in hh else re.sub(r'\s*\(PPT[^)]*\)', '', hh)
                    lines.append((sh, vv))
                body = ''.join(f'<div class="cc-l"><b>{esc(k)}</b>{hj2(v) if k == "처방" else v}</div>' if k else f'<div class="cc-l">{v}</div>' for k, v in lines)
                o.append(row(lab, hearts(top), body, tips)); cur = None
                continue
            if not r:
                continue  # full-width remark under a pattern table
            vv, tips = rich(cells(r['tr'])[-1])
            if r['top'] is None:
                gp = group(tr)
                if gp is not cur and gp is not None:
                    o.append(f'<tr><td colspan="2" class="cc-g">{esc(name(cells(gp)[0]))}</td></tr>')
                cur = gp
                o.append(row(fix(name(cells(tr)[0])), r['h'], hj2(vv), tips, gp is not None))
                continue
            if cur is not top:
                cur = top
                gp = group(top) if re.match('[①-⑩]', name(g[0][0])) else None
                o.append(f'<tr><td colspan="2" class="cc-g">{esc((name(cells(gp)[0]) + " › " if gp is not None else "") + name(g[0][0]))}</td></tr>')
            o.append(row(name(cells(r['tr'])[0]), r['h'], hj2(vv), tips, True))
        return o

    def why(nid):
        n = notes.get(nid)
        if not n:
            return ''
        used.add(nid)
        k = ''.join(f'<tr><th>{md(x)}</th><td>{md(y)}</td></tr>' for x, y in n.get('key', []))
        return ('<div class="cc-why">' + ''.join(f'<p>{md(x)}</p>' for x in n['why'])
                + (f'<table class="cc-key"><tbody>{k}</tbody></table>' if k else '') + '</div>')

    for ci, ch in enumerate(chapters):
        res.append(f'<div class="cc-ch">{ci + 1:02d} · {esc(ch["title"])}</div>' + why(ch['id']).replace('cc-why', 'cc-why cc-flow'))
        left, prev = {}, ''
        tops = [c for c in ch['sec'].select('div.card') if not c.find_parent('div', class_='card')]
        ids = {c.get('id', '') for c in tops}
        for c in tops:  # an exam card belongs to the sub-topic it names, else to the one right above it
            if 'exam-ana-card' not in c.get('class', []):
                prev = prev if c.get('id', 'subquiz').startswith('subquiz') else c['id']
                continue
            aid = c.get('id', '').replace('ana-', '', 1)
            x = next((x for x in ch['anas'] if x['id'] == aid), None)
            if x:
                left.setdefault(next((i for i in (aid, aid.replace('card-', '', 1)) if i in ids), prev), []).append(x)
        chosen = [r for ri, r in enumerate(ch['rows']) if (ci, ri) in sel]
        seen = 0
        for card in ch['sec'].select('div.card'):
            cid = card.get('id', '')
            if card.find_parent('div', class_='card') or 'exam-ana-card' in card.get('class', []) or not cid:
                continue
            rs = [r for r in chosen if r['tr'].find_parent('div', id=cid) is card]
            seen += len(rs)
            xs = left.pop(cid, [])
            if not rs and not xs and cid not in notes:
                continue
            hd = card.select_one('.card-header span')
            t = notes.get(cid, {}).get('title') or re.sub(r'\s+', ' ', re.sub('[♥★🔥]', '', txt(hd))).strip().replace(' )', ')')
            res.append(f'<section class="cc" data-id="{cid}"><h3>{esc(t)}</h3>' + why(cid))
            rows_html, said = '', ''
            for x in block(card, rs):  # a nested sub-table is also printed inside its parent row: keep the first
                v = re.sub(r'<[^>]+>|[\s—]', '', x.split('<td>', 1)[-1])
                if v in said and ('cc-g' not in x or len(v) > 40):
                    continue
                rows_html += x; said += v
            if rows_html:
                res.append('<div class="cc-h">📌 외울 것</div><div class="table-wrap"><table class="tbl cc-t"><tbody>' + rows_html + '</tbody></table></div>')
            for x in xs:
                sub = ' · ' + re.sub(r'^제\d+장 ', '', x['t']) if len(xs) > 1 else ''
                res.append(f'<div class="cc-h">🔎 기출 체크 <small>{esc(x["tag"] + sub)}</small></div><div class="table-wrap"><table class="tbl cc-t"><tbody>')
                for k, c in zip(('🎯 핵심', '⚖️ 감별', '⚠️ 함정'), x['c']):
                    its = [i for i in items(c) if not re.fullmatch(r'[^.]{0,12}\d+문항이다\.', re.sub('<[^>]+>', '', i[1]).strip())]
                    res.append(f'<tr><th>{k}</th><td>' + ''.join(
                        f'<div class="cc-e{" cc-s" if sub else ""}">' + (f'<strong class="cc-lb">{lb}</strong> ' if lb else '') + hj2(body) + '</div>'
                        for lb, body, sub in its) + '</td></tr>')
                res.append('</tbody></table></div>')
            res.append('</section>')
        if left or seen != len(chosen):
            sys.exit(f'{ch["id"]}: rows {seen}/{len(chosen)}, exam cards without a sub-topic {list(left)}')
    miss = (set(notes) - {'_fix'} | {x for x, _ in notes.get('_fix', [])}) - used
    if miss:
        sys.exit(f'notes or fixes that matched nothing: {sorted(miss)}')
    return '\n'.join(res)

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
html = core_html() if a.core else '\n'.join(out)
plain = len(re.sub(r'<[^>]+>', '', html))
html = ('<div class="card-header" style="background:rgba(245,158,11,0.12);"><span>🔒 시험장 최종 점검 — 챕터별 핵심 정리 · 기출 체크 '
        f'(약 {plain // 550}분)</span></div><div class="card-body">' + html + '</div>')
def rx_card():
    """Collect every 변증 table whose last column is 처방 into one 탕치기 drill card."""
    out, n = [], 0
    def cz(x):
        return re.sub(r'\s+', '', x).replace('♥', '').replace('🔥', '')
    mly = json.load(open(a.mly, encoding='utf-8'))['items'] if a.mly else []
    for m in mly:
        m['_a'] = [cz(x) for x in m['a'] if cz(x)]
    used = set()
    for sec in soup.select('section.section-block'):
        if sec.get('id', '') in SKIP:
            continue
        for tb in sec.select('table'):
            if tb.find_parent(class_=re.compile(r'exam-ana-card|quiz-card|quiz-feedback')):
                continue
            th = [txt(x) for x in tb.select('thead th')]
            if len(th) < 3 or '처방' not in th[-1]:
                continue
            ci = next((i for i, x in enumerate(th) if '치법' in x), None)
            card = tb.find_parent(class_='card')
            hd = card.select_one('.card-header span') if card else None
            title = re.sub(r'\s*\(.*?출제.*?\)', '', txt(hd)) if hd else ''
            body, carry = [], {}
            for tr in tb.select(':scope > tbody > tr'):
                cells = tr.find_all('td', recursive=False)
                full, k = [], 0
                for col in range(len(th)):
                    if col in carry and carry[col][1] > 0:
                        full.append(carry[col][0]); carry[col][1] -= 1
                    elif k < len(cells):
                        c = cells[k]; k += 1; full.append(c)
                        rs = int(c.get('rowspan', 1) or 1)
                        if rs > 1:
                            carry[col] = [c, rs - 1]
                    else:
                        full.append(None)
                if None in full:
                    continue
                pills = full[-1].select('.rx-pill')
                if not pills:
                    continue
                lab = ' · '.join(dict.fromkeys(clip(txt(full[i]).replace('♥', '').replace('🔥', '').strip(), 34)
                                               for i in range(len(th) - 1) if i != ci and i < 2 and '임상' not in th[i] and '증상' not in th[i]))
                hot = bool(re.search(r'출제|\d차 Q\d', txt(full[0])))
                lab = re.sub(r'\s*\(\s*\d차 Q\d+[^)]*\)', '', lab)
                rt = cz(''.join(txt(c) for c in full))
                tips = []
                for c in full:  # public inline mnemonics already on the page
                    for m in c.select('.inline-mly, .mly-inl, .pv-mly'):
                        tips.append(txt(m).replace('🐴', '').strip())
                        m.decompose()
                for i, m in enumerate(mly):  # private mnemonics matched by their cell keywords
                    if m['_a'] and all(x in rt for x in m['_a']):
                        used.add(i); tips.append(m['t'])
                if mly and not tips:
                    continue  # with --mly the locked card keeps only rows that carry a mnemonic
                fa = clip(txt(full[ci]).replace('♥', ''), 40) if ci is not None else ''
                rx = '<br/>'.join(hs(hearts(p)) + '<strong>' + esc(txt(p).replace('♥', '').strip()) + '</strong>' for p in pills)
                for tip in dict.fromkeys(x for x in tips if x):
                    rx += ('<div style="margin-top:3px;font-size:0.86em;color:#7a4a2e;background:rgba(245,158,11,0.10);'
                           f'border-radius:4px;padding:2px 6px;">🐴 {esc(tip)}</div>')
                star = ' <span style="color:#c92a2a;font-size:0.85em;">★기출</span>' if hot else ''
                body.append(f'<tr><th style="width:26%;font-size:0.88em;word-break:keep-all;line-height:1.35;">{esc(lab)}{star}</th>'
                            f'<td style="width:22%;font-size:0.88em;">{esc(fa)}</td><td>{rx}</td></tr>')
                n += 1
            if body:
                out.append(HD.replace('colspan="2"', 'colspan="3"') + esc(title) + '</td></tr>')
                out.extend(body)
    if mly:
        print('mly matched', len(used), '/', len(mly))
        if a.dump:  # unmatched list goes next to the dump (scratch only)
            open(a.dump + '.mlymiss.txt', 'w', encoding='utf-8').write(
                '\n'.join(m['s'] + ' | ' + ' / '.join(m['a']) for i, m in enumerate(mly) if i not in used))
    if not out:
        return ''
    head = '🐴 탕치기 말야마 — 변증 → 처방 → 암기법 ' if mly else '💊 탕치기 모음 — 변증 → 치법 → 처방 '
    note = ('처방 정리 표(아래 📋 변증 → 처방 한눈에 정리)에 대응하는 말야마만 모았다.' if mly else
            '처방 쓰기 10문항 대비. 변증만 보고 처방을 떠올린 뒤 오른쪽 칸으로 확인한다.')
    return ('<div class="card-header" style="background:rgba(201,42,42,0.10);margin-top:14px;"><span>' + head +
            f'({n}행)</span></div><div class="card-body"><div class="table-wrap"><table class="tbl"><tbody>'
            '<tr><td colspan="3" style="font-size:0.9em;">' + note + ' ♥ = RC야마 강조, ★기출 = 실제 출제.</td></tr>'
            + '\n'.join(out) + '</tbody></table></div></div>')

if a.rx:
    rc = rx_card()
    html += rc
    print('rx card chars', len(re.sub(r'<[^>]+>', '', rc)))
print(a.code, 'chapters', len(chapters), 'yama rows', len(sel), 'ana', sum(len(c['anas']) for c in chapters),
      'chars', plain, f'~{plain // 550}분')
if a.dump:
    open(a.dump, 'w', encoding='utf-8').write(html)
OPEN = ('rad', 'bi', 'sasang', 'neuro', 'ent', 'yak', 'rehab', 'acukim', 'aculee', 'lung')  # no key needed: plain json (same list in sum_lock.py)
if a.code in OPEN and not a.core:
    json.dump({'html': html.replace('🔒 ', '📌 ', 1)}, open(f'pv/sum_{a.code}.json', 'w', encoding='utf-8', newline='\n'), ensure_ascii=False)
    print('wrote', f'pv/sum_{a.code}.json')
elif pw:
    key = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=b'kmed-pv-salt-v1!', iterations=200000).derive(pw.encode())
    iv = os.urandom(12)
    ct = AESGCM(key).encrypt(iv, json.dumps({'html': html}, ensure_ascii=False).encode(), None)
    os.makedirs('pv', exist_ok=True)
    open(f'pv/sum_{a.code}.bin', 'wb').write(iv + ct)
    print('wrote', f'pv/sum_{a.code}.bin', (len(ct) + 12) // 1024, 'KB')
