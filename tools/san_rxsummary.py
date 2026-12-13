"""Insert (or refresh) the public '변증 → 처방 한눈에 정리' section on the 산과 page,
right under the locked exam-room summary (<!-- pv-sum:end -->), in the same format as the
other subjects' #sec-rxsummary (처방 가리기 toggle, click a cell to reveal).

Rows come from every body table whose last column is 처방 (rowspans resolved).
usage: python -X utf8 tools/san_rxsummary.py [page]
"""
import re, sys
from bs4 import BeautifulSoup

page = sys.argv[1] if len(sys.argv) > 1 else '산과_기말핵심_기출마스터북.html'
raw = open(page, encoding='utf-8', newline='').read()
S, E = '<!-- rxs-san:start -->', '<!-- rxs-san:end -->'
if S in raw:
    raw = raw[:raw.index(S)] + raw[raw.index(E) + len(E):].lstrip('\n')
soup = BeautifulSoup(raw, 'html.parser')
SKIP = ('sec-rxsummary', 'sec-rxindex')


def txt(e):
    return ' '.join(e.get_text(' ').split())


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def clip(s, n):
    # cut at a separator so a hanja term is never split from its (reading)
    if len(s) <= n:
        return s
    cut = max(s.rfind(sep, 0, n) for sep in (', ', ' · ', '·', ' / ', ' '))
    return (s[:cut] if cut > n // 2 else s[:n]).rstrip(' ,·/') + '…'


def hearts(e):
    runs = [len(r) for r in re.findall('♥+', e.get_text())]
    return min(max(runs), 3) if runs else 0


def clean(e):
    for m in e.select('.inline-mly, .mly-inl, .pv-mly'):
        m.decompose()
    return txt(e).replace('♥', '').replace('🔥', '').strip()


groups, n = [], 0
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
        si = next((i for i, x in enumerate(th) if '증상' in x), None)
        card = tb.find_parent(class_='card')
        hd = card.select_one('.card-header span') if card else None
        title = re.sub(r'^\d+-\d+\.\s*', '', txt(hd)) if hd else ''
        title = re.sub(r'\s+—\s.*$', '', title)
        rows, carry = [], {}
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
            hot = bool(re.search(r'출제|\d차 Q\d', txt(full[0])))
            lab = ' · '.join(dict.fromkeys(clean(full[i]) for i in range(len(th) - 1)
                                           if i not in (ci, si) and i < 2))
            lab = re.sub(r'\s*\(\s*\d차 Q\d+[^)]*\)', '', lab)
            sym = clip(clean(full[si]), 90) if si is not None else ''
            fa = clean(full[ci]) if ci is not None else ''
            rx = ', '.join((f'<span class="rc-h">{"♥" * hearts(p)}</span>' if hearts(p) else '') + esc(clean(p)) for p in pills)
            star = ' <span class="tag tag-exam" style="font-size:0.72em;padding:0 5px;">★기출</span>' if hot else ''
            rows.append(f'<tr><td><strong>{esc(lab)}</strong>{star}</td><td>{esc(sym)}</td><td>{esc(fa)}</td><td class="rxs-rx">{rx}</td></tr>')
            n += 1
        if rows:
            href = '#' + card.get('id') if card and card.get('id') else '#'
            groups.append(f'<tr class="grp"><td colspan="4"><a href="{href}">{esc(title)}</a></td></tr>')
            groups.extend(rows)


FC_HTML = """<div id="san-fc" style="display:none;margin:4px 0 12px;border:1.5px solid #e8590c;border-radius:10px;padding:12px 14px;background:rgba(232,89,12,0.05);">
<div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;">
<span class="fc-g" style="font-size:0.85em;color:#a3401c;font-weight:700;"></span>
<span style="display:flex;gap:6px;flex-wrap:wrap;"><button class="rxs-btn" type="button" onclick="sanFc.shuffle()">🔀 섞기</button><button class="rxs-btn" type="button" onclick="sanFc.close()">✕ 닫기</button></span>
</div>
<div style="font-size:0.78em;color:#888;margin:8px 0 2px;">핵심 증상</div>
<div class="fc-q" style="font-size:1.08em;line-height:1.55;font-weight:600;min-height:2.2em;"></div>
<div class="fc-h" style="display:none;margin-top:8px;font-size:0.92em;color:#7a4a2e;background:rgba(245,158,11,0.12);border-radius:6px;padding:4px 8px;"></div>
<div class="fc-a" style="display:none;margin-top:8px;border-top:1px dashed #e8a37a;padding-top:8px;line-height:1.6;"></div>
<div style="display:flex;gap:6px;margin-top:10px;flex-wrap:wrap;">
<button class="rxs-btn" type="button" onclick="sanFc.prev()">◀ 이전</button>
<button class="rxs-btn" type="button" onclick="sanFc.hint()">💡 힌트(변증·치법)</button>
<button class="rxs-btn" type="button" onclick="sanFc.flip()" style="font-weight:700;">👀 정답 (Space)</button>
<button class="rxs-btn" type="button" onclick="sanFc.next()">다음 ▶</button>
</div>
<div style="font-size:0.75em;color:#999;margin-top:6px;">증상 보고 탕을 떠올린 뒤 정답 확인 · 키보드: Space 정답, ← → 이동</div>
</div>
<script>
/* san-fc: 핵심 증상 → 탕 맞추기 flashcards built from the table below */
var sanFc = (function () {
  var cards = [], order = [], i = 0, box = null;
  function build() {
    cards = []; var g = "";
    document.querySelectorAll("#card-rxsummary table.rxs-tbl > tbody > tr").forEach(function (tr) {
      if (tr.classList.contains("grp")) { g = tr.textContent.trim(); return; }
      var td = tr.children; if (td.length < 4) return;
      cards.push({ g: g, b: td[0].innerHTML, s: td[1].textContent.trim(), f: td[2].textContent.trim(), r: td[3].innerHTML });
    });
    order = cards.map(function (_, k) { return k; }); i = 0;
  }
  function show() {
    var c = cards[order[i]]; if (!c) return;
    box.querySelector(".fc-g").textContent = (i + 1) + " / " + order.length + " · " + c.g;
    box.querySelector(".fc-q").innerHTML = c.s ? c.s.replace(/&/g, "&amp;").replace(/</g, "&lt;") : "<span style='color:#999'>(증상 칸 없음 — 변증 보고 맞추기)</span> " + c.b;
    var h = box.querySelector(".fc-h"); h.style.display = "none"; h.innerHTML = "<b>변증</b> " + c.b + (c.f ? " · <b>치법</b> " + c.f : "");
    var a = box.querySelector(".fc-a"); a.style.display = "none";
    a.innerHTML = "<div><b>변증</b> " + c.b + (c.f ? " · <b>치법</b> " + c.f : "") + "</div><div style='font-size:1.1em;margin-top:4px;'><b>처방</b> " + c.r + "</div>";
  }
  function key(e) {
    if (!box || box.style.display === "none" || /INPUT|TEXTAREA|SELECT/.test((e.target || {}).tagName || "")) return;
    if (e.key === " ") { e.preventDefault(); api.flip(); } else if (e.key === "ArrowRight") api.next(); else if (e.key === "ArrowLeft") api.prev();
  }
  var api = {
    open: function () { box = document.getElementById("san-fc"); if (!cards.length) build(); box.style.display = "block"; show(); box.scrollIntoView({ block: "nearest" }); },
    close: function () { if (box) box.style.display = "none"; },
    flip: function () { var a = box.querySelector(".fc-a"); a.style.display = a.style.display === "none" ? "block" : "none"; },
    hint: function () { box.querySelector(".fc-h").style.display = "block"; },
    next: function () { i = (i + 1) % order.length; show(); },
    prev: function () { i = (i - 1 + order.length) % order.length; show(); },
    shuffle: function () { for (var k = order.length - 1; k > 0; k--) { var j = Math.floor(Math.random() * (k + 1)); var t = order[k]; order[k] = order[j]; order[j] = t; } i = 0; show(); }
  };
  document.addEventListener("keydown", key);
  return api;
})();
</script>"""

btn = ("var c=this.closest('.card');c.classList.toggle('rxs-hide');c.querySelectorAll('.rxs-on').forEach(function(e){e.classList.remove('rxs-on')});"
       "this.textContent=c.classList.contains('rxs-hide')?'👁 처방 보이기':'🙈 처방 가리기'")
sec = f'''{S}
<section class="section-block" id="sec-rxsummary">
<div class="section-header" onclick="toggleSection(this)">
<h2><span class="sec-num">08</span> 📋 산과 한방 변증 → 처방 한눈에 정리 (탕치기)</h2>
<span class="section-meta">{n}개 변증</span>
</div>
<div class="section-body">
<div class="card" id="card-rxsummary">
<div class="card-header"><span>08-1. 변증 → 처방 한눈에 정리 — 탕치기 대비</span><div class="tag-group"><span class="tag tag-rx">{n}개 변증</span><button class="rxs-btn" onclick="sanFc.open()" type="button" style="font-weight:700;">🃏 플래시카드</button><button class="rxs-btn" onclick="{btn}" type="button">🙈 처방 가리기</button></div></div>
<div class="card-body">
<p class="rx-note">산과 본문 변증표의 <strong>변증 → 치법 → 처방</strong>을 질환별로 한 장에 모았습니다. 처방 가리기를 누르면 처방 칸이 흐려지고, 칸을 누르면 하나씩 확인할 수 있어요. ♥ = RC야마 강조, ★기출 = 실제 출제. (본문 표에서 자동 취합) <strong>🃏 플래시카드</strong>: 핵심 증상만 보고 탕 맞추기.</p>
{FC_HTML}
<div class="table-wrap"><table class="tbl tbl-flat rxs-tbl" onclick="var c=event.target.closest('td.rxs-rx');if(c&amp;&amp;this.closest('.card').classList.contains('rxs-hide'))c.classList.toggle('rxs-on')">
<thead><tr><th style="width:19%;">변증</th><th style="width:34%;">핵심 증상</th><th style="width:17%;">치법</th><th style="width:30%;">처방</th></tr></thead>
<tbody>
{chr(10).join(groups)}
</tbody></table></div>
</div>
</div>
</div>
</section>
{E}
'''
anchor = '<!-- pv-sum:end -->\n'
assert raw.count(anchor) == 1
raw = raw.replace(anchor, anchor + sec)
li = '<li><a href="#card-rxsummary">8-1. 변증→처방 한눈에 정리(탕치기)</a></li>\n'
if 'href="#card-rxsummary"' not in raw.split('</nav>')[0]:
    a = '<li><a href="#card-rxindex">'
    i = raw.index(a)
    raw = raw[:i] + li + raw[i:]
open(page, 'w', encoding='utf-8', newline='').write(raw)
print('rows', n)
