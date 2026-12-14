"""Link every past-exam question of a subject page to the row of the core book it was asked from.

The question already names its sub-topic (its ↗ link), so only the row inside that sub-topic is chosen here: by shared
rare character pairs between the answer (weighted most), its explanation, the stem and each row. A question that fits
no row well stays in the sub-topic's own list. Wrong picks are fixed by hand in ../kmed-private/core_exam_fix.txt
(one per line: <page key> <qid> <text found in the right row | ->; '-' = keep it in the list).

What to take from each question is written by hand in ../kmed-private/core_exam_key_<key>.txt, one line each:
  <qid>[ <same question>…] | <deciding clue of a long stem> | <what tells the answer from the look-alikes>
  #<sub-topic id> | <⚖️ line> | <⚠️ line>      replaces these two lines of the 🔎 table (empty = keep, - = drop)
  +<qid> <n> | <why option n is right / wrong>   replaces the page's own note in the full option list (FULL below)

usage: python -X utf8 tools/core_exam.py <page.html> <key> <dump.html>...   prints every link for review
"""
import collections, html, math, os, re, sys
from bs4 import BeautifulSoup

FIX = '../kmed-private/core_exam_fix.txt'
KEYS = '../kmed-private/core_exam_key_%s.txt'
FULL = {'gan': '22학번'}  # this year's exams are shown with every option explained
BAD = []  # hand links that no longer fit exactly one row
NEG = re.compile(r'옳지\s*않|틀린|아닌|아니|(?<!지나지 )않는(?!다)|않은\s*것|잘못|거리가|관련\s*없|해당하지|먼 것|부적절')
TR = re.compile(r'<tr>.*?</tr>', re.S)


def plain(t):
    return ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', t)).split())


def lines(el):
    """the element's own lines as safe html: only <strong> is kept, ♥ is dropped"""
    el = BeautifulSoup(str(el), 'html.parser')
    for x in el.select('button, .ex-hint'):
        x.decompose()
    for x in el.find_all(['br', 'p', 'li', 'div', 'tr']):
        x.insert_before('\n') if x.name == 'br' else (x.insert_before('\n'), x.insert_after('\n'))
    for x in el.find_all(['strong', 'b']):
        x.insert_before('\ue000'); x.insert_after('\ue001')
    out, bold = [], False
    for ln in el.get_text('').replace('♥', '').split('\n'):
        ln = ' '.join(ln.split())
        ln, bold = ('\ue000' if bold else '') + ln, (ln.rfind('\ue000') > ln.rfind('\ue001')) or (bold and '\ue001' not in ln)
        ln += '\ue001' if bold else ''
        if ln.strip('\ue000\ue001 '):
            out.append(re.sub(r'<strong>\s*</strong>', '', html.escape(ln, quote=False).replace('\ue000', '<strong>').replace('\ue001', '</strong>')).strip())
    return out


def split_answer(ls):
    """long model answers: a heading joins its text, ①②③ and 'A: … / B: …' get their own lines"""
    out = []
    for ln in ls:
        if out and re.fullmatch(r'<strong>[^<]{2,24}</strong>', out[-1]) and len(ls) > 1:
            out[-1] += ': ' + ln
        else:
            out.append(ln)
    res = []
    for ln in out:
        if len(plain(ln)) > 45:
            if len(re.findall(r'[①-⑩](?!~)', ln)) >= 2:
                ln = re.sub(r'(?:\s*(?:→|/|,)\s*|\s+)(?=(?:<strong>)?[②-⑩](?!~))', '\n', ln)
            ln = re.sub(r'\s+/\s+(?=(?:<strong>)?[^/:<]{1,26}(?:</strong>)?\s*:)',  # not inside (A: … / B: …)
                        lambda m, t=ln: m[0] if t[:m.start()].count('(') > t[:m.start()].count(')') else '\n', ln)
        res += [x for x in ln.split('\n') if x.strip()]
    return res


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
        sh = lines(st)
        sh[:1] = [re.sub(r'^\d{1,3}\.\s*', '', x) for x in sh[:1]]
        opts = {o['data-idx']: re.sub(r'^\s*(?:□\s*)?(?:[①-⑳]|\(?\d+[.)])?\s*', '', plain(o.decode_contents())) for o in q.select('.quiz-opt')}
        fb = q.select_one('.quiz-feedback')
        why, whyt, ah, full = '', '', [], []
        if opts:
            idx = [i for i in (q.get('data-answer') or '').split(',') if i in opts]
            ans = [opts[i] for i in idx]
            for tr in fb.select('.exp-tbl tbody tr') if fb else []:
                td = tr.find_all('td', recursive=False)
                if len(td) >= 3 and any(a and a in plain(td[0].decode_contents()) for a in ans):
                    why += ' ' + plain(td[-1].decode_contents()); whyt += ' ' + ' '.join(td[-1].get_text('').split())
            ah = [html.escape(a, quote=False) for a in ans]
            notes = [' '.join(tr.find_all('td', recursive=False)[-1].get_text('').split()) for tr in fb.select('.exp-tbl tbody tr')] if fb else []
            full = [(k, opts[o], o in idx, notes[k] if len(notes) == len(opts) else '') for k, o in enumerate(opts)]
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
                ah = split_answer([re.sub(r'^(?:<strong>)?정답(?:</strong>)?\s*:?\s*', '', x) for x in lines(t)])
                ans = [re.sub(r'^(?:정답\s*:?\s*)?(?:모범답안\s*:?)?\s*', '', plain(t.decode_contents()))]
        if not any(ans) and fb:  # essay: the model answer is a two-column table
            ah = [f'<strong>{"".join(lines(c[0]))}</strong>: {" ".join(lines(c[-1]))}'.replace('<strong><strong>', '<strong>').replace('</strong></strong>', '</strong>')
                  for c in (tr.find_all('td', recursive=False) for tr in fb.select('tbody tr')) if len(c) > 1]
            ans = [' / '.join(': '.join(plain(c.decode_contents()) for c in tr.find_all('td', recursive=False)) for tr in fb.select('tbody tr'))]
        ox = set(ans) <= {'O (맞다)', 'X (틀리다)'}
        if not why and fb:
            whyt = ' '.join(' '.join(tr.find_all('td')[1].get_text('').split()) for tr in fb.select('tr')
                            if len(tr.find_all('td', recursive=False)) == 2 and plain(tr.td.decode_contents()).startswith('해설'))
            why = ' '.join(plain(tr.find_all('td')[1].decode_contents()) for tr in fb.select('tr')
                           if len(tr.find_all('td', recursive=False)) == 2 and plain(tr.td.decode_contents()).startswith('해설'))
        ans = [a for a in ans if a]
        out[j['href'][1:]].append({'id': q['data-qid'], 'lab': lab, 'stem': stem, 'ans': ans, 'why': why[:600],
                                   'sh': sh, 'ah': [x for x in ah if x], 'whyt': whyt, 'pic': bool(st.find('img')), 'full': full, 'neg': bool(opts) and not ox and bool(NEG.search(stem[-60:])), 'edge': '경계' in b.get_text()})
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


def keys(key):
    """-> ({qid: (clue, difference, [other qids])}, {sub-topic: (⚖️, ⚠️)}, {(qid, option no.): note}, {folded-in qids})"""
    k, chk, opt, dup = {}, {}, {}, set()
    fn = KEYS % key
    for n, ln in enumerate(open(fn, encoding='utf-8') if os.path.exists(fn) else [], 1):
        ln = ln.strip()
        if not ln or ln.startswith('//'):
            continue
        p = [x.strip() for x in ln.split('|')]
        if ln[0] == '+':
            a, b = p[0][1:].split()
            opt[a, int(b) - 1] = p[1]; continue
        if len(p) != 3:
            sys.exit(f'{fn}:{n} needs 3 fields')
        if ln[0] == '#':
            chk[p[0][1:]] = p[1:]; continue
        ids = p[0].split()
        if any(i in k or i in dup for i in ids):
            sys.exit(f'{fn}:{n} {p[0]} written twice')
        k[ids[0]] = (p[1], p[2], ids[1:]); dup |= set(ids[1:])
    return k, chk, opt, dup


def rich(t):
    return re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', html.escape(t, quote=False))


def note(t):
    """an option note of the page without page numbers and remarks about the answer sheet itself"""
    t = ' '.join(x for x in t.split('↳') if not re.search(r'해설지|작성자|RC ?야마|수업에서|복기|보았|판단했', x) or '↳' not in t)
    return re.sub(r'\s*\(p\.[\d,~ p.]+\)', '', t).strip()


def item(q):
    """one past-exam line: how it was asked, the clue, the answer, what tells it from the look-alikes"""
    esc = lambda t: html.escape(t, quote=False)
    a, stem, tags = ' / '.join(q['ans']), list(q['sh']), []
    m = re.search(r'\s*\(([^()]*(?:단답|서술|주관식)[^()]*)\)\s*$', stem[-1]) if stem else None
    if m:  # our own note about the question type, not part of the question
        tags.append(m[1]); stem[-1] = stem[-1][:m.start()]
    tags += ['사진 문제'] * q['pic'] + ['범위 경계'] * q['edge']
    tag, more, ah = '답', '', [re.sub(r'\s*\((?:RC)?야마 p\.[^()]*\)', '', x) for x in q['ah']]
    if a in ('O (맞다)', 'X (틀리다)'):
        a = a[0]; ah = [a]
        more = lead(q['whyt']) if a == 'X' else ''
    elif q['neg']:
        tag, more = '틀린 보기', lead(q['whyt'])
    clue, diff = q.get('key') or ('', '')
    stem, full = [x for x in stem if x], q.get('show_full')
    long = len(stem) > 2 or len(''.join(stem)) > 75
    out = (f'<div class="ex-i{" ex-now" if full else ""}" id="ex-{q["id"]}"><div class="ex-m">' + ''.join(f'<b class="ex-y">♥ {esc(x)}</b>' for x in q.get('labs', [q['lab']]))
           + ''.join(f'<i>{esc(t)}</i>' for t in tags) + '</div>')
    ask = f'<div class="ex-q{" long" if long and not full and not clue else ""}">{"<br/>".join(stem)}</div>'
    fold = clue and long and not full
    out += '' if fold else ask
    line = lambda c, t, b: f'<em{c}>{t}</em>{b}'
    ls = [line(' class="ex-c"', '단서', f'<div>{rich(clue)}</div>')] if clue else []
    if a:
        short = len(ah) == 1 and len(re.sub('<[^>]+>', '', ah[0])) <= 45
        body = re.sub('</?strong>', '', ah[0]) if short else ''.join(f'<div>{x}</div>' for x in ah)
        ls.append(line('', tag, f'<div class="{"ex-s" if short else "ex-l"}">{body}</div>'))
    if diff:
        ls.append(line(' class="ex-d"', '구별', f'<div>{rich(diff)}</div>'))
    elif more:
        ls.append(f'<p>{esc(more)}</p>')
    if ls:
        out += f'<div class="ex-a">{"".join(ls)}</div>'
    if full:
        out += '<div class="ex-o">' + ''.join(
            f'<div class="{"o" if ok else "x"}{" hit" if hit else ""}"><b>{"○" if ok else "×"}</b><div>{esc(t)}' + (f'<p>{rich(w)}</p>' if w else '') + '</div></div>' for t, ok, hit, w in full) + '</div>'
    if fold:
        out += f'<details class="ex-f"><summary>문제 원문</summary>{ask}</details>'
    return out + '</div>'


def block(qs, show=2):
    """newest first; the same question printed twice is shown once; from the third on folded away"""
    seen, its, now = set(), [], 0
    for q in sorted(qs, key=lambda q: -int((re.match(r'\d+', q['lab']) or [0])[0])):
        k = (q['lab'], q['stem'][:25])
        if k not in seen:
            seen.add(k); its.append(item(q)); now += bool(q.get('show_full'))
    show = max(show, now)
    if len(its) > show + 1:
        its = its[:show] + [f'<details class="ex-more"><summary>기출 {len(its) - show}개 더 보기</summary>{"".join(its[show:])}</details>']
    return ''.join(its)


def learn(qs, key):
    """put the hand-written points on the questions and fold repeated questions into their newest one"""
    k, chk, opt, dup = keys(key)
    by = {q['id']: q for v in qs.values() for q in v}
    for i in [*k, *dup, *(a for a, _ in opt)]:
        if i not in by:
            BAD.append(f'{i} is not on the page')

    def alike(a, b):
        A, B = ({t[i:i + 2] for i in range(len(t) - 1)} for t in (re.sub(r'[^가-힣a-z0-9㐀-鿿]', '', x.lower()) for x in (a, b)))
        return len(A & B) / max(1, min(len(A), len(B)))
    for i, (clue, diff, same) in k.items():
        if i not in by:
            continue
        q = by[i]
        q['key'], q['labs'] = (clue, diff), [by[x]['lab'] for x in [i, *same] if x in by]
        q['labs'] = sorted(dict.fromkeys(q['labs']), key=lambda t: -int((re.match(r'\d+', t) or [0])[0]))
        for x in same:  # what the other version counted as right too
            for t, h in zip(by[x]['ans'], by[x]['ah']) if x in by and len(by[x]['ans']) == len(by[x]['ah']) else []:
                if re.search(r'[가-힣]{3}.*\s', t) and all(alike(t, y) < .5 for y in q['ans']):
                    q['ans'].append(t); q['ah'].append(h)
                    print(f'  + {i} ← {x}: {t}')
        q['lab'] = q['labs'][0]
    for q in by.values():
        if FULL.get(key) and q['lab'].startswith(FULL[key]) and q['full']:
            q['show_full'] = [(t, hit != q['neg'], hit, opt.get((q['id'], n)) or note(w)) for n, t, hit, w in q['full']]
    return {s: [q for q in v if q['id'] not in dup] for s, v in qs.items()}, chk


def recheck(sec, c):
    """swap the ⚖️ / ⚠️ lines of the 🔎 table for the hand-written ones"""
    at = sec.find('🔎 기출 체크')
    for icon, name, t in (('⚖️', '감별', c[0]), ('⚠️', '함정', c[1])):
        if not t:
            continue
        i = sec.find(f'<tr><th>{icon}', at)
        new = '' if t == '-' else f'<tr><th>{icon} {name}</th><td>' + ''.join(f'<div class="cc-e">{rich(x.strip())}</div>' for x in t.split('//')) + '</td></tr>\n'
        if i >= 0:
            sec = sec[:i] + new + sec[sec.index('</tr>', i) + 5:].lstrip('\n')
        elif new:
            e = sec.index('</tbody>', at)
            sec = sec[:e] + new + sec[e:]
    return sec


def with_exams(body, page, key):
    """put every past-exam question under the row it was asked from; -> (body, linked, listed)"""
    fx, n = fixes(key), [0, 0]
    qs, chk = learn(questions(page), key)
    left = set(chk)

    def one(m):
        sec = m[0]
        if m[1] in chk:
            sec = recheck(sec, chk[m[1]]); left.discard(m[1])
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
    src = open(page, encoding='utf-8').read() if left else ''  # the other part of a two-part book is fine
    BAD.extend(f'#{x}' for x in left if f'id="{x}"' not in src)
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
