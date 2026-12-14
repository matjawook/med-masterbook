"""Link every past-exam question of a subject page to the row of the core book it was asked from.

The question already names its sub-topic (its ↗ link), so only the row inside that sub-topic is chosen here: by shared
rare character pairs between the answer (weighted most), its explanation, the stem and each row. A question that fits
no row well stays in the sub-topic's own list. Wrong picks are fixed by hand in ../kmed-private/core_exam_fix.txt
(one per line: <page key> <qid> <text found in the right row | ->; '-' = keep it in the list).

usage: python -X utf8 tools/core_exam.py <page.html> <key> <dump.html>...   prints every link for review
"""
import collections, html, math, os, re, sys
from bs4 import BeautifulSoup

FIX = '../kmed-private/core_exam_fix.txt'
BAD = []  # hand links that no longer fit exactly one row
NEG = re.compile(r'옳지\s*않|틀린|아닌|아니|않는|않은\s*것|잘못|거리가|해당하지|먼 것|부적절')
TR = re.compile(r'<tr>.*?</tr>', re.S)


def plain(t):
    return ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', t)).split())


def grams(t):
    t = re.sub(r'(?<=[㐀-鿿豈-﫿)])\(|\)', ' ', t.lower())
    out = set()
    for w in re.findall(r'[가-힣]+|[㐀-鿿豈-﫿]+|[a-z0-9.₁₂%°+-]+', t):
        if w[0] >= '㐀':
            out |= {w[i:i + 2] for i in range(len(w) - 1)}
            if len(w) >= 3:
                out |= {w[i:i + 3] for i in range(len(w) - 2)}
        elif len(w) > 1:
            out.add(w)
    return out


def label(badge):
    """'간계 20학번 3-2 기말 19번 · 경계' -> '20학번 기말 19'; '' when it is not a past exam"""
    m = re.search(r'(\d\d)학번 (\d-\d) (\S+) R?([\d-]+)번', badge)
    if m:
        return f'{m[1]}학번 {"" if m[2] == "3-2" else m[2] + " "}{m[3]} {m[4]}번'
    m = re.match(r'서포트 기출.*\((\d)차 Q(\d+)\)', badge)
    return f'서포트 {m[1]}차 {m[2]}번' if m else ''


def questions(page):
    soup = BeautifulSoup(open(page, encoding='utf-8').read(), 'html.parser')
    out = collections.defaultdict(list)
    for q in soup.select('.quiz-card'):
        j, st, b = q.select_one('.exam-q-jump'), q.select_one('.quiz-stem'), q.select_one('.exam-q-badge')
        lab = label(b.get_text()) if b else ''
        if not (j and st and lab):
            continue
        for x in st.select('.ex-hint, button'):
            x.decompose()
        stem = re.sub(r'^\d{1,3}\.\s*', '', plain(st.decode_contents()))
        opts = {o['data-idx']: re.sub(r'^\s*(?:□\s*)?(?:[①-⑳]|\(?\d+[.)])?\s*', '', plain(o.decode_contents())) for o in q.select('.quiz-opt')}
        fb = q.select_one('.quiz-feedback')
        why = ''
        if opts:
            idx = [i for i in (q.get('data-answer') or '').split(',') if i in opts]
            ans = [opts[i] for i in idx]
            for tr in fb.select('.exp-tbl tbody tr') if fb else []:
                td = tr.find_all('td', recursive=False)
                if len(td) >= 3 and any(a and a in plain(td[0].decode_contents()) for a in ans):
                    why += ' ' + plain(td[-1].decode_contents())
        else:
            ans, t = [], None
            for tr in fb.select('tr') if fb else []:
                td = tr.find_all(['td', 'th'], recursive=False)
                if len(td) == 2 and plain(td[0].decode_contents()) == '정답':
                    t = td[1]
                elif len(td) == 2 and plain(td[0].decode_contents()).startswith('해설'):
                    why += ' ' + plain(td[1].decode_contents())
            if t is None and fb and fb.find('p'):
                t = fb.find('p')
            if t is not None:
                for x in t.select('span'):  # (주차 · 단원) note
                    x.decompose()
                ans = [re.sub(r'^(?:정답\s*:?\s*)?(?:모범답안\s*:?)?\s*', '', plain(t.decode_contents()))]
        if not any(ans) and fb:  # essay: the model answer is a two-column table
            ans = [' / '.join(': '.join(plain(c.decode_contents()) for c in tr.find_all('td', recursive=False)) for tr in fb.select('tbody tr'))]
        ox = set(ans) <= {'O (맞다)', 'X (틀리다)'}
        if not why and fb:
            why = ' '.join(plain(tr.find_all('td')[1].decode_contents()) for tr in fb.select('tr')
                           if len(tr.find_all('td', recursive=False)) == 2 and plain(tr.td.decode_contents()).startswith('해설'))
        ans = [a for a in ans if a]
        out[j['href'][1:]].append({'id': q['data-qid'], 'lab': lab, 'stem': stem, 'ans': ans, 'why': why[:600],
                                   'neg': bool(opts) and not ox and bool(NEG.search(stem[-60:])), 'edge': '경계' in b.get_text()})
    return out


def rows(sec):
    """[(start, end, heading text, all text)] of the 📌 rows of one sub-topic"""
    i = sec.find('📌 외울 것')
    if i < 0:
        return []
    out, grp = [], ''
    for m in TR.finditer(sec, i, sec.index('</table>', i)):
        if 'class="cc-g"' in m[0]:
            grp = plain(m[0]); continue
        head, _, body = m[0].partition('</th>')
        out.append((m.start(), m.end(), plain(head).replace('♥', '').strip(), plain(body), grp))
    return out


def fixes(key):
    out = {}
    for ln in open(FIX, encoding='utf-8') if os.path.exists(FIX) else []:
        p = ln.rstrip('\n').split(' ', 2)
        if len(p) == 3 and p[0] == key:
            out[p[1]] = p[2]
    return out


def link(sec, qs, fix):
    """-> ({row index: [question]}, [left over])"""
    rs, put, rest = rows(sec), collections.defaultdict(list), []
    g = [(grams(r[2]), grams(r[3]), grams(r[4])) for r in rs]
    df = collections.Counter(x for a, b, c in g for x in a | b | c)
    N = len(rs) + 1
    for q in qs:
        f = fix.get(q['id'])
        if f == '-':
            rest.append(q); continue
        if f:
            hit = [k for k, r in enumerate(rs) if f in f'{r[4]} › {r[2]} — {r[3]}']
            if len(hit) != 1:
                BAD.append(f'{q["id"]} {f!r} fits {len(hit)} rows'); continue
            put[hit[0]].append(dict(q, s=99, gap=99)); continue
        A, S, W = grams(' '.join(q['ans'])), grams(q['stem']), grams(q['why'])
        if q['neg']:
            A, W = set(), A | W
        sc = []
        for k, (h, b, c) in enumerate(g):
            s = 0
            for x in A | S | W:
                w = (3 if x in A else 0) + (1.6 if x in S else 0) + (0.7 if x in W else 0)
                if x in h or x in b or x in c:
                    s += w * math.log(N / df[x]) * (1.5 if x in h else 1 if x in b else 0.8)
            sc.append(s / (1 + 0.12 * math.log(1 + len(b))))
        o = sorted(range(len(sc)), key=lambda k: -sc[k])
        top = sc[o[0]] if o else 0
        gap = top / sc[o[1]] if len(o) > 1 and sc[o[1]] else 9
        if top < 14 or gap < 1.12:
            rest.append(dict(q, s=top, gap=gap, best=o[0] if o else None))
        else:
            put[o[0]].append(dict(q, s=top, gap=gap))
    return put, rest


def lead(t):
    """first sentence of an explanation, without the leading verdict"""
    t = re.sub(r'^(?:해설\s*:?\s*)?(?:맞다|맞음|틀리다|틀렸다|틀림|옳다|옳음|옳지 않다|아니다|오답|정답)\s*[.,—–:-]\s*', '', t.split('↳')[0].strip())
    t = re.sub(r'\s*\((?:RC ?야마|야마|해설지|rc\.)[^)]*\)', '', t)
    m = re.match(r'.{12,120}?(?:다|요|음|함|됨|임)[.]', t)
    return (m[0] if m else t if len(t) <= 120 else t[:118].rstrip() + '…').strip()


def item(q):
    """one past-exam line: where it came from, how it was asked, what the answer was"""
    esc = lambda t: html.escape(t, quote=False)
    a = ' / '.join(q['ans'])
    tag, more = '답', ''
    if a in ('O (맞다)', 'X (틀리다)'):
        a = a[0]
        more = lead(q['why']) if a == 'X' else ''
    elif q['neg']:
        tag, more = '틀린 보기', lead(q['why'])
    edge = '<i>범위 경계</i>' if q['edge'] else ''
    out = f'<div class="ex-i"><b class="ex-y">♥ {esc(q["lab"])}</b>{edge}<span class="ex-q{" long" if len(q["stem"]) > 60 else ""}">{esc(q["stem"])}</span>'
    if a:
        out += f'<span class="ex-a"><em>{tag}</em>{esc(a)}' + (f'<small>{esc(more)}</small>' if more else '') + '</span>'
    return out + '</div>'


def block(qs, show=2):
    """newest first; the same question printed twice is shown once; from the third on folded away"""
    seen, its = set(), []
    for q in sorted(qs, key=lambda q: -int((re.match(r'\d+', q['lab']) or [0])[0])):
        k = (q['lab'], q['stem'][:25])
        if k not in seen:
            seen.add(k); its.append(item(q))
    if len(its) > show + 1:
        its = its[:show] + [f'<details><summary>기출 {len(its) - show}개 더 보기</summary>{"".join(its[show:])}</details>']
    return ''.join(its)


def with_exams(body, page, key):
    """put every past-exam question under the row it was asked from; -> (body, linked, listed)"""
    qs, fx, n = questions(page), fixes(key), [0, 0]

    def one(m):
        sec = m[0]
        put, rest = link(sec, qs.get(m[1], []), fx)
        rs, cut = rows(sec), []
        for k, its in put.items():
            n[0] += len(its)
            cut.append((rs[k][1] - len('</td></tr>'), f'<div class="cc-ex">{block(its)}</div>'))
        if rest:
            n[1] += len(rest)
            i = sec.find('📌 외울 것')
            i = sec.index('</table></div>', i) + len('</table></div>') if i >= 0 else sec.index('</h3>') + 5
            cut.append((i, f'<div class="cc-ex cc-rest"><div class="ex-h">♥ 이 소단원의 다른 기출</div>{block(rest, 3)}</div>'))
        for at, t in sorted(cut, reverse=True):
            assert not t.startswith('<div class="cc-ex">') or sec[at:at + 10] == '</td></tr>'
            sec = sec[:at] + t + sec[at:]
        return sec
    body = re.sub(r'<section class="cc" data-id="([^"]+)">.*?</section>', one, body, flags=re.S)
    if BAD:
        sys.exit(FIX + ': ' + ' / '.join(BAD))
    return body, n


if __name__ == '__main__':
    qs, fx, n = questions(sys.argv[1]), fixes(sys.argv[2]), [0, 0]
    for d in sys.argv[3:]:
        for m in re.finditer(r'<section class="cc" data-id="([^"]+)">.*?</section>', open(d, encoding='utf-8').read(), re.S):
            put, rest = link(m[0], qs.get(m[1], []), fx)
            rs = rows(m[0])
            print('##', m[1])
            show = lambda q: f"{q['id']} {'✗' if q['neg'] else ''}{q['stem'][:46]}…{q['stem'][-22:] if len(q['stem']) > 70 else ''} ▶ {' / '.join(q['ans'])[:60]}"
            for k in sorted(put):
                print(f'  [{rs[k][4][:18]}›{rs[k][2][:26]}] {rs[k][3][:30]}')
                for q in put[k]: print('     ', show(q), f"({q['s']:.0f},{q['gap']:.1f})"); n[0] += 1
            for q in rest:
                b = q.get('best'); print('   ?', show(q), f"({q.get('s', 0):.0f},{q.get('gap', 0):.2f} {rs[b][2][:20] if b is not None else ''})"); n[1] += 1
    print(n)
