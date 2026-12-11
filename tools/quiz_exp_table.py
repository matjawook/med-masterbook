"""Convert prose quiz explanations into tables (DEC-017 style).

MCQ (3+ options): 선지 | 판정 | 해설·근거 table. Per-option lines ("① (X) ...") go to their rows;
other explanation lines stay above the table (종합 해설). If there are no per-option lines,
the explanation goes into the answer row (single answer) or a full-width row.
OX / short answer: two-column 정답 / 해설 table.
Nothing is written that was not already in the explanation.

usage: python -X utf8 tools/quiz_exp_table.py <html>... [--dry]
"""
import sys, re, io
from bs4 import BeautifulSoup, NavigableString, Tag

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
MK = '①②③④⑤⑥⑦⑧⑨⑩'
META = re.compile(r'출제\s*\d+\s*회|동일 문항|복수정답|⚠️')
HDR = re.compile(r'^(핵심\s*)?(해설|선지별\s*해설|종합\s*해설|해설\s*및\s*야마\s*근거|핵심\s*해설\s*및\s*야마\s*근거|오답\s*해설|정답\s*해설)\s*[:：]?$')
LEAD = re.compile(r'^((?:<[^>]+>|\s|•)*)')


def frag(html):
    return BeautifulSoup(html, 'html.parser')


def clean_line(h):
    h = h.strip()
    h = re.sub(r'^(\s|•|&nbsp;)+', '', h)
    return h.strip()


def line_text(h):
    return re.sub(r'\s+', ' ', frag(h).get_text()).strip()


def strip_markers(h):
    # remove leading option markers (possibly inside leading tags) and a following (O)/(X)
    m = re.match(r'^((?:<[^>]+>|\s|[' + MK + r',·、/])+)', h)
    if m:
        h = re.sub('[' + MK + r',·、/]', '', m.group(1)) + h[m.end():]
    h = re.sub(r'^((?:<[^>]+>|\s)*)[\(\[]\s*[OX○×]\s*[\)\]]\s*[:：.\-—–]?\s*', r'\1', h)
    h = re.sub(r'^((?:<[^>]+>|\s)*)[OX]\s*[:：.\-—–]\s*', r'\1', h)
    h = re.sub(r'^(<strong>\s*</strong>|<b>\s*</b>|\s)+', '', h)
    return str(frag(h)).strip()


def split_lines(nodes_html):
    h = re.sub(r'</p>\s*<p[^>]*>', '<br/>', nodes_html)
    h = re.sub(r'</?p[^>]*>', '<br/>', h)
    parts = re.split(r'<br\s*/?>', h)
    out = []
    for p in parts:
        p = str(frag(clean_line(p))).strip()
        if line_text(p):
            out.append(p)
    return out


LABEL = re.compile(r'^\s*(정답|모범답안|모범\s*답안)\s*(\([^)]*\))?\s*[:：]?\s*')


def parse_answer(line):
    f = frag(line)
    st = f.find('strong')
    if st is None or not LABEL.match(st.get_text()):
        return None
    label = '모범답안' if '모범' in st.get_text() else '정답'
    inner = ''.join(str(x) for x in st.contents)
    ans = LABEL.sub('', re.sub(r'^\s*', '', inner), count=1) if not inner.lstrip().startswith('<') else re.sub(r'(정답|모범\s*답안)\s*(\([^)]*\))?\s*[:：]?', '', inner, count=1)
    src, extra = '', []
    for sib in list(st.next_siblings):
        if isinstance(sib, Tag) and sib.name == 'span' and 'opacity' in (sib.get('style') or ''):
            src += ' ' + str(sib)
        else:
            extra.append(str(sib))
    extra = ''.join(extra).strip()
    if not line_text(ans):
        ans, extra = extra, ''
    else:
        if re.match(r'^\([^()]*(\([^()]*\)[^()]*)*\)$', line_text(extra)):
            src += ' <span style="opacity:0.8;font-size:0.88em;">' + extra + '</span>'
            extra = ''
    extra = re.sub(r'^(\s|—|–|-|:)+', '', extra)
    return label, ans.strip(), src, extra


def convert(card, soup):
    fb = card.select_one('.quiz-feedback')
    if not fb or fb.find('table') or fb.find(['img', 'ul', 'ol', 'div', 'textarea', 'input']):
        return None
    lines = split_lines(''.join(str(x) for x in fb.contents))
    if not lines:
        return None
    k = next((i for i, l in enumerate(lines[:3]) if parse_answer(l)), None)
    if k is None:
        return None
    label, answer_html, src_html, extra = parse_answer(lines[k])
    lines = lines[:k] + ([extra] if line_text(extra) else []) + lines[k + 1:]
    meta = [l for l in lines if META.search(line_text(l)) and len(line_text(l)) < 160]
    lines = [l for l in lines if l not in meta and not HDR.match(line_text(l).rstrip(':： '))]
    lines = [l for l in lines if not re.match(r'^✔\s*[' + MK + r'\s,]+$', line_text(l))]
    opts = card.select('.quiz-opt')
    typ = card.get('data-type')
    ans_raw = card.get('data-answer')
    mcq = typ == 'mcq' and len(opts) > 2 and ans_raw not in (None, '')
    if not line_text(answer_html) and not lines:
        return None
    if mcq and not lines:
        return None

    def kv(rows):
        body = ''.join(f'<tr><td class="kc"><strong>{k}</strong></td><td>{v}</td></tr>' for k, v in rows if line_text(v))
        return ('<div class="table-wrap" style="margin-top:6px;"><table class="tbl exp-tbl"><thead><tr>'
                '<th style="width:18%;">구분</th><th style="width:82%;">내용</th></tr></thead><tbody>' + body + '</tbody></table></div>')

    new = []
    if not mcq:
        if not line_text(answer_html):
            answer_html, lines = '<br/>'.join(lines), []
        new.append(kv([(label, answer_html + src_html), ('해설', '<br/>'.join(lines))]))
    else:
        try:
            ans = {int(x) for x in ans_raw.split(',') if x.strip() != ''}
        except ValueError:
            return None
        per, general = {}, []
        for l in lines:
            t = line_text(l)
            m = re.match(r'^([' + MK + r'](?:\s*[,·、/]\s*[' + MK + r'])*)(?![' + MK + r'])', t)
            if m:
                idxs = [MK.index(c) for c in m.group(1) if c in MK]
                if all(i < len(opts) for i in idxs):
                    body = strip_markers(l)
                    for i in idxs:
                        if line_text(body):
                            per.setdefault(i, []).append(body)
                        else:
                            per.setdefault(i, [])
                    continue
            general.append(l)
        full_row = ''
        if not any(per.values()):
            per = {}
            if len(ans) == 1:
                per[next(iter(ans))] = ['<br/>'.join(general)]
            else:
                full_row = '<tr><td class="kc"><strong>해설</strong></td><td colspan="2">' + '<br/>'.join(general) + '</td></tr>'
            general = []
        trs = []
        for i, o in enumerate(opts):
            ot = o.get_text(' ', strip=True)
            mk = ''
            if ot and ot[0] in MK:
                mk, ot = ot[0], ot[1:].strip()
            elif ot.startswith('□'):
                ot = ot[1:].strip()
            if not mk and len(opts) <= 10:
                mk = MK[i]
            judge = '<strong>O</strong>' if i in ans else 'X'
            exp = '<br/>'.join(per.get(i, []))
            trs.append(f'<tr><td class="qo"><strong>{mk}</strong> {ot}</td><td style="text-align:center;">{judge}</td><td>{exp}</td></tr>')
        new.append(f'<p><strong>정답: {answer_html}</strong>{src_html}</p>')
        if general:
            new.append('<p>' + '<br/>'.join(general) + '</p>')
        new.append('<div class="table-wrap" style="margin-top:6px;"><table class="tbl exp-tbl"><thead><tr>'
                   '<th style="width:34%;">선지</th><th style="width:8%;">판정</th><th style="width:58%;">해설 · 근거</th></tr></thead><tbody>'
                   + ''.join(trs) + full_row + '</tbody></table></div>')
    if meta:
        new.append('<p class="exp-meta">' + '<br/>'.join(meta) + '</p>')
    fb.clear()
    for h in new:
        for x in list(frag(h).contents):
            fb.append(x)
    return 'mcq' if mcq else 'kv'


def main():
    dry = '--dry' in sys.argv
    for path in [a for a in sys.argv[1:] if not a.startswith('--')]:
        src = open(path, encoding='utf-8').read()
        soup = BeautifulSoup(src, 'html.parser')
        stats = {}
        for c in soup.select('.quiz-card'):
            r = convert(c, soup)
            stats[r] = stats.get(r, 0) + 1
        print(path[:14], stats)
        if not dry:
            open(path, 'w', encoding='utf-8').write(str(soup))


main()
