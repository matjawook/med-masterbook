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
            sym = ''
            if si is not None:
                subs = full[si].select('tr')
                if subs:  # sub-table: one labelled line per row (임상증상 / 舌脈)
                    parts = []
                    for r in subs:
                        k_, v_ = r.find(['th', 'td']), r.find('td', class_='sub-v')
                        if v_ is None:
                            continue
                        kk = clean(k_) if k_ is not v_ else ''
                        parts.append((f'<b class="rxs-k">{esc(kk)}</b> ' if kk else '') + esc(clip(clean(v_), 80)))
                    sym = '<br/>'.join(parts)
                else:
                    sym = esc(clip(clean(full[si]), 90))
            fa = clean(full[ci]) if ci is not None else ''
            rx = ', '.join((f'<span class="rc-h">{"♥" * hearts(p)}</span>' if hearts(p) else '') + esc(clean(p)) for p in pills)
            star = ' <span class="tag tag-exam" style="font-size:0.72em;padding:0 5px;">★기출</span>' if hot else ''
            rows.append(f'<tr><td><strong>{esc(lab)}</strong>{star}</td><td>{sym}</td><td>{esc(fa)}</td><td class="rxs-rx">{rx}</td></tr>')
            n += 1
        if rows:
            href = '#' + card.get('id') if card and card.get('id') else '#'
            groups.append(f'<tr class="grp"><td colspan="4"><a href="{href}">{esc(title)}</a></td></tr>')
            groups.extend(rows)


FC_HTML = """<style>
@media (max-width:640px){#san-fc .sfc-grps{flex-wrap:nowrap !important;overflow-x:auto;padding-bottom:6px;}#san-fc .sfc-grps .sfc-chip{flex:0 0 auto;white-space:nowrap;}}
#san-fc{display:none;scroll-margin-top:calc(var(--study-header-height, 4rem) + var(--study-nav-height, 3rem) + 12px);margin:6px 0 14px;}
#san-fc .sfc-head{display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;margin-bottom:10px;}
#san-fc .sfc-cnt{font-weight:700;font-size:0.95rem;color:#c2410c;background:#fff4e6;padding:4px 12px;border-radius:999px;border:1px solid #f3c9a3;}
#san-fc .sfc-row{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 8px;align-items:center;}
#san-fc .sfc-chip{border:1px solid #e9d8c4;background:#fbf7f1;color:inherit;border-radius:999px;padding:5px 11px;font-size:0.8rem;font-weight:600;cursor:pointer;transition:all .15s;}
#san-fc .sfc-chip:hover{background:#f6eadb;}
#san-fc .sfc-chip.on{background:#e8590c;border-color:#e8590c;color:#fff;}
#san-fc .sfc-scene{perspective:1600px;margin-top:6px;}
#san-fc .sfc-card{position:relative;min-height:330px;transition:transform .48s;transform-style:preserve-3d;cursor:pointer;}
#san-fc .sfc-card.fl{transform:rotateY(180deg);}
#san-fc .sfc-face{position:absolute;inset:0;backface-visibility:hidden;-webkit-backface-visibility:hidden;border-radius:14px;padding:20px 22px 16px;display:flex;flex-direction:column;overflow:auto;border:1px solid #ecd9c3;box-shadow:0 6px 18px rgba(122,74,46,0.10);background:#fffdf9;}
#san-fc .sfc-back{transform:rotateY(180deg);background:#fdf3e7;}
#san-fc .sfc-lab{font-size:0.8rem;font-weight:700;color:#c2410c;margin-bottom:4px;display:flex;flex-wrap:wrap;align-items:center;gap:6px;}
#san-fc .sfc-hot{display:inline-block;background:#fff0f0;color:#c92a2a;border:1px solid #f5c2c2;border-radius:6px;padding:1px 8px;font-size:0.72rem;font-weight:800;}
#san-fc .sfc-st{display:inline-block;border-radius:6px;padding:1px 8px;font-size:0.72rem;font-weight:700;}
#san-fc .sfc-st.unk{background:#fff0f0;color:#c92a2a;}
#san-fc .sfc-st.knw{background:#ebfbee;color:#2b8a3e;}
#san-fc .sfc-sub{font-size:0.76rem;font-weight:700;color:#9a8572;margin-top:10px;}
#san-fc .sfc-qt{font-size:1.1rem;font-weight:600;line-height:1.75;margin:6px 0 auto;}\n#san-fc .sfc-qt .rxs-k{display:inline-block;min-width:4.6em;font-size:0.78rem;color:#9a8572;font-weight:700;margin-right:6px;}\n.rxs-tbl .rxs-k{color:#9a8572;font-size:0.85em;margin-right:3px;}
#san-fc .sfc-hint{margin-top:10px;font-size:0.9rem;line-height:1.6;color:#7a4a2e;background:#fff4e0;border-left:3px solid #f08c00;border-radius:6px;padding:6px 10px;}
#san-fc .sfc-hbtn{align-self:flex-start;margin-top:10px;border:1px dashed #e8590c;background:transparent;color:#c2410c;border-radius:8px;padding:5px 12px;font-size:0.82rem;font-weight:600;cursor:pointer;}
#san-fc .sfc-tip{text-align:right;font-size:0.76rem;color:#a8998a;margin-top:auto;padding-top:10px;}
#san-fc .sfc-nm{font-size:1.05rem;font-weight:700;color:#7a4a2e;margin:4px 0 2px;}
#san-fc .sfc-fa{font-size:0.92rem;color:#8a7461;font-weight:600;margin-bottom:8px;}
#san-fc .sfc-rx{font-size:1.32rem;font-weight:800;line-height:1.7;color:#c2410c;border-top:1px solid #ecd9c3;padding-top:10px;}
#san-fc .sfc-rx .rc-h{font-size:0.9em;}
#san-fc .sfc-judge,#san-fc .sfc-nav{display:flex;gap:8px;margin-top:10px;flex-wrap:wrap;}
#san-fc .sfc-judge button,#san-fc .sfc-nav button{flex:1;min-width:90px;padding:10px 0;border-radius:10px;font-size:0.93rem;font-weight:700;cursor:pointer;transition:all .15s;}
#san-fc .sfc-unk{border:1.5px solid #e03131;background:#fff0f0;color:#c92a2a;}
#san-fc .sfc-knw{border:1.5px solid #2f9e44;background:#ebfbee;color:#2b8a3e;}
#san-fc .sfc-unk.on{background:#e03131;color:#fff;}
#san-fc .sfc-knw.on{background:#2f9e44;color:#fff;}
#san-fc .sfc-nav button{border:1px solid #e9d8c4;background:#fbf7f1;color:inherit;font-weight:600;}
#san-fc .sfc-nav .sfc-main{background:#e8590c;border-color:#e8590c;color:#fff;font-weight:700;}
#san-fc .sfc-empty{padding:40px 14px;text-align:center;color:#9a8572;background:#fbf7f1;border-radius:12px;border:1px solid #ecd9c3;}
html.dark #san-fc .sfc-face,body.dark #san-fc .sfc-face{background:#2a2420;border-color:#4a3c30;color:#eee;}
html.dark #san-fc .sfc-back,body.dark #san-fc .sfc-back{background:#33291f;}
@media (max-width:600px){#san-fc .sfc-face{padding:16px 14px;}#san-fc .sfc-card{min-height:380px;}}
</style>
<div id="san-fc">
<div class="sfc-head"><span class="sfc-cnt">0 / 0</span>
<span class="sfc-row" style="margin:0;"><button class="sfc-chip" type="button" data-act="shuffle">🔀 섞기</button><button class="sfc-chip" type="button" data-act="unk">❌ 모름만</button><button class="sfc-chip" type="button" data-act="hot">★ 기출만</button><button class="sfc-chip" type="button" data-act="close">✕ 닫기</button></span></div>
<div class="sfc-row sfc-grps"></div>
<div class="sfc-body"></div>
</div>
<script>
/* san-fc v2: 핵심 증상 → 탕 맞추기, styled after the 침구의학김 flashcards */
var sanFc = (function () {
  var LS = "san_rxfc_status_v1";
  var all = [], list = [], i = 0, box = null, grp = "", onlyUnk = false, onlyHot = false, shuffled = false;
  var st = {}; try { st = JSON.parse(localStorage.getItem(LS) || "{}"); } catch (e) {}
  function save() { try { localStorage.setItem(LS, JSON.stringify(st)); } catch (e) {} }
  function esc(s) { return s.replace(/&/g, "&amp;").replace(/</g, "&lt;"); }
  function shortG(g) { return g.split(" · ")[0].replace(/\\s*변증.*$/, ""); }
  function build() {
    all = []; var g = "";
    document.querySelectorAll("#card-rxsummary table.rxs-tbl > tbody > tr").forEach(function (tr) {
      if (tr.classList.contains("grp")) { g = tr.textContent.trim(); return; }
      var td = tr.children; if (td.length < 4) return;
      var b = td[0].cloneNode(true), hot = !!b.querySelector(".tag-exam");
      b.querySelectorAll(".tag-exam").forEach(function (x) { x.remove(); });
      var name = b.textContent.trim();
      all.push({ k: g + "|" + name, g: g, b: name, hot: hot, s: td[1].innerHTML.trim(), f: td[2].textContent.trim(), r: td[3].innerHTML });
    });
    var seen = {}, html = '<button class="sfc-chip on" type="button" data-g="">전체</button>';
    all.forEach(function (c) { if (!seen[c.g]) { seen[c.g] = 1; html += '<button class="sfc-chip" type="button" data-g="' + esc(c.g).replace(/"/g, "&quot;") + '">' + esc(shortG(c.g)) + "</button>"; } });
    box.querySelector(".sfc-grps").innerHTML = html;
  }
  function filter() {
    list = all.filter(function (c) { return (!grp || c.g === grp) && (!onlyUnk || st[c.k] === "unk") && (!onlyHot || c.hot); });
    if (shuffled) for (var k = list.length - 1; k > 0; k--) { var j = Math.floor(Math.random() * (k + 1)); var t = list[k]; list[k] = list[j]; list[j] = t; }
    i = 0; render();
  }
  function render() {
    var body = box.querySelector(".sfc-body");
    box.querySelector(".sfc-cnt").textContent = list.length ? (i + 1) + " / " + list.length : "0 / 0";
    box.querySelectorAll(".sfc-grps .sfc-chip").forEach(function (b) { b.classList.toggle("on", b.dataset.g === grp); });
    box.querySelector('[data-act="unk"]').classList.toggle("on", onlyUnk);
    box.querySelector('[data-act="hot"]').classList.toggle("on", onlyHot);
    box.querySelector('[data-act="shuffle"]').classList.toggle("on", shuffled);
    if (!list.length) { body.innerHTML = '<div class="sfc-empty">해당하는 카드가 없어요.</div>'; return; }
    var c = list[i], s = st[c.k];
    var badge = (c.hot ? '<span class="sfc-hot">★기출</span>' : "") + (s ? '<span class="sfc-st ' + s + '">' + (s === "unk" ? "모름" : "앎") + "</span>" : "");
    var q = c.s ? c.s : '<span style="color:#a8998a">(증상 칸 없음 — 변증 보고 맞추기)</span> ' + esc(c.b);
    body.innerHTML =
      '<div class="sfc-scene"><div class="sfc-card">' +
      '<div class="sfc-face sfc-front"><div class="sfc-lab">' + esc(shortG(c.g)) + badge + '</div><div class="sfc-sub">핵심 증상</div><div class="sfc-qt">' + q + '</div>' +
      (c.s ? '<button class="sfc-hbtn" type="button">💡 힌트: 변증 · 치법</button>' : "") + '<div class="sfc-tip">카드를 누르면 정답 (Space)</div></div>' +
      '<div class="sfc-face sfc-back"><div class="sfc-lab">' + esc(shortG(c.g)) + badge + '</div><div class="sfc-nm">' + esc(c.b) + '</div>' +
      (c.f ? '<div class="sfc-fa">치법 · ' + esc(c.f) + "</div>" : "") + '<div class="sfc-rx">' + c.r + '</div><div class="sfc-tip">다시 누르면 앞면</div></div>' +
      "</div></div>" +
      '<div class="sfc-judge"><button class="sfc-unk' + (s === "unk" ? " on" : "") + '" type="button" data-st="unk">❌ 모름</button><button class="sfc-knw' + (s === "knw" ? " on" : "") + '" type="button" data-st="knw">⭕ 앎</button></div>' +
      '<div class="sfc-nav"><button type="button" data-act="prev">◀ 이전</button><button class="sfc-main" type="button" data-act="flip">뒤집기</button><button type="button" data-act="next">다음 ▶</button></div>';
    var card = body.querySelector(".sfc-card");
    card.onclick = function (e) {
      if (e.target.closest(".sfc-hbtn")) {
        var h = document.createElement("div"); h.className = "sfc-hint";
        h.textContent = "변증 " + c.b + (c.f ? " · 치법 " + c.f : ""); e.target.replaceWith(h); return;
      }
      card.classList.toggle("fl");
    };
    body.querySelectorAll(".sfc-judge button").forEach(function (b) {
      b.onclick = function () { st[c.k] = st[c.k] === b.dataset.st ? undefined : b.dataset.st; if (!st[c.k]) delete st[c.k]; save(); api.next(); };
    });
  }
  function key(e) {
    if (!box || box.style.display === "none" || /INPUT|TEXTAREA|SELECT/.test((e.target || {}).tagName || "")) return;
    if (e.key === " ") { e.preventDefault(); api.flip(); } else if (e.key === "ArrowRight") api.next(); else if (e.key === "ArrowLeft") api.prev();
  }
  var api = {
    open: function () {
      box = document.getElementById("san-fc");
      if (!all.length) {
        build();
        box.addEventListener("click", function (e) {
          var b = e.target.closest("button"); if (!b || !box.contains(b)) return;
          if (b.dataset.g !== undefined && b.closest(".sfc-grps")) { grp = b.dataset.g; filter(); return; }
          var a = b.dataset.act;
          if (a === "shuffle") { shuffled = !shuffled; filter(); } else if (a === "unk") { onlyUnk = !onlyUnk; filter(); }
          else if (a === "hot") { onlyHot = !onlyHot; filter(); } else if (a === "close") api.close();
          else if (a === "prev") api.prev(); else if (a === "next") api.next(); else if (a === "flip") api.flip();
        });
        filter();
      }
      var sec = box.closest(".section-block"); if (sec) sec.classList.remove("collapsed");
      var toc = document.getElementById("tocDrawer"); if (toc) toc.classList.remove("open");
      box.style.display = "block"; render(); box.scrollIntoView({ block: "start", behavior: "instant" });
    },
    close: function () { if (box) box.style.display = "none"; },
    flip: function () { var c = box && box.querySelector(".sfc-card"); if (c) c.classList.toggle("fl"); },
    next: function () { if (list.length) { i = (i + 1) % list.length; render(); } },
    prev: function () { if (list.length) { i = (i - 1 + list.length) % list.length; render(); } }
  };
  document.addEventListener("keydown", key);
  /* any #san-fc link (this page, portal) opens the cards directly */
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest('a[href="#san-fc"]');
    if (a && !e.ctrlKey && !e.metaKey) { e.preventDefault(); api.open(); }
  }, true);
  function fromHash() { if (location.hash === "#san-fc") api.open(); }
  window.addEventListener("load", fromHash);
  window.addEventListener("hashchange", fromHash);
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
