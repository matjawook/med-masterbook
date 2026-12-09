"""Dump an RC yama PDF as plain text with color marks, for reading (not auto-placement).

Usage: python -X utf8 tools/rc_yama/yama_dump.py <yama.pdf> [out.md] [--pages 3-20]

Marks:  [[red text]] = red 0xff0000 (this year's emphasis)
        {{blue text}} = blue 0x0000ff (last year)
        Hearts (♥) are kept as-is. Inline footnote refs like "51)" are stripped;
        footnote bodies (professor comments) are kept and prefixed "(각주)".
"""
import sys, re, io, unicodedata
import pymupdf

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
argv = sys.argv[1:]
rng = None
if '--pages' in argv:
    i = argv.index('--pages')
    a, b = argv[i + 1].split('-')
    rng = (int(a), int(b))
    del argv[i:i + 2]
pdf = argv[0]
out = argv[1] if len(argv) > 1 else None

RED, BLUE = 0xff0000, 0x0000ff
FOOT = re.compile(r'(?<=[가-힣\.\)\]A-Za-z])\s?\d{1,3}\)(?=\s|$|[,.])')
JUNK = re.compile(r'-?\s*\d+\s*-?|-|RC|야마|-RC|산과학기말|부인과학기말|[,.:()]')


def nfc(s):
    return re.sub('[豈-﫿]', lambda m: unicodedata.normalize('NFC', m.group()), s)


def visual_lines(page):
    """Group spans from all blocks into visual lines by vertical center, left to right."""
    spans = []
    for blk in page.get_text('dict')['blocks']:
        for ln in blk.get('lines', []):
            for sp in ln['spans']:
                if sp['text'].strip():
                    x0, y0, x1, y1 = sp['bbox']
                    spans.append(((y0 + y1) / 2, x0, x1, sp))
    spans.sort(key=lambda t: (t[0], t[1]))
    rows = []
    for yc, x0, x1, sp in spans:
        if rows and abs(rows[-1][0] - yc) <= 3:
            rows[-1][1].append((x0, x1, sp))
        else:
            rows.append([yc, [(x0, x1, sp)]])
    for _, row in rows:
        row.sort(key=lambda t: t[0])
        yield row


lines = []
doc = pymupdf.open(pdf)
for pno, page in enumerate(doc, 1):
    if rng and not (rng[0] <= pno <= rng[1]):
        continue
    lines.append(f'\n## p{pno}')
    for row in visual_lines(page):
        txt = ''
        prev_x1 = None
        for x0, x1, sp in row:
            t = nfc(sp['text'])
            gap = ' ' if prev_x1 is not None and x0 - prev_x1 > 1.5 else ''
            prev_x1 = x1
            if sp['color'] == RED:
                t = '[[' + t + ']]'
            elif sp['color'] == BLUE:
                t = '{{' + t + '}}'
            txt += gap + t
        txt = txt.replace(']][[', '').replace('}}{{', '')
        txt = FOOT.sub('', re.sub(r'\s+', ' ', txt)).strip()
        txt = re.sub(r'^(\d{2,3})\)\s*', '(각주) ', txt)
        if not txt or JUNK.fullmatch(txt):
            continue
        lines.append(txt)

text = '\n'.join(lines)
if out:
    open(out, 'w', encoding='utf-8').write(text)
    print(f'wrote {out}: {len(lines)} lines')
else:
    print(text)
