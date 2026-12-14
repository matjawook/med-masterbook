"""Insert (or refresh) the exam-room summary card (locked, or folded and open for OPEN codes) at the bottom of a subject page.

The page holds only an empty #pv-sum div and an inconspicuous key box (#pv-k, reused when the page already has one); the summary itself lives encrypted in pv/sum_<code>.bin
(built by tools/sum_build.py). The derived key is shared with the private-mnemonic lock
(localStorage kmed_pv_key_v1), so a browser that already unlocked one opens the other too.

usage: python -X utf8 tools/sum_lock.py <page.html> <code>
"""
import re, sys
page, code = sys.argv[1], sys.argv[2]
OPEN = ('rad', 'bi', 'sasang', 'neuro', 'ent', 'yak', 'rehab', 'acukim', 'aculee', 'lung')  # no key: plain pv/sum_<code>.json in a folded box (same list in sum_build.py)
s = open(page, encoding='utf-8', newline='').read()
S, E = '<!-- pv-sum:start -->', '<!-- pv-sum:end -->'
block = S + '''
<div id="pv-sum" style="margin-top:28px;"></div>
<script>
/* pv-sum v2 */
(function () {
  var FILE = "pv/sum___CODE__.bin", LS = "kmed_pv_key_v1";
  var SALT = new TextEncoder().encode("kmed-pv-salt-v1!");
  var box = document.getElementById("pv-sum");
  if (!box || !window.crypto || !crypto.subtle) return;
  var inp = document.getElementById("pv-k");
  if (!inp) {
    inp = document.createElement("input");
    inp.type = "password"; inp.id = "pv-k"; inp.autocomplete = "off"; inp.spellcheck = false;
    inp.setAttribute("aria-label", "메모");
    inp.style.cssText = "width:64px;height:20px;margin-left:8px;padding:0 4px;border:0;border-bottom:1px dotted transparent;background:transparent;color:inherit;font-size:11px;opacity:0.18;";
    inp.addEventListener("focus", function () { inp.style.opacity = "1"; inp.style.outline = "none"; inp.style.borderBottomColor = "currentColor"; });
    inp.addEventListener("blur", function () { inp.style.opacity = "0.18"; inp.style.borderBottomColor = "transparent"; });
    var at = document.getElementById("modeStatText");
    if (at && at.parentNode) at.parentNode.insertBefore(inp, at);
    else { var h = document.querySelector(".header-controls") || document.querySelector("header") || document.body; h.appendChild(inp); }
  }
  function b2u(b) { var s = atob(b), u = new Uint8Array(s.length); for (var i = 0; i < s.length; i++) u[i] = s.charCodeAt(i); return u; }
  function u2b(u) { var s = ""; for (var i = 0; i < u.length; i++) s += String.fromCharCode(u[i]); return btoa(s); }
  function derive(pw) {
    return crypto.subtle.importKey("raw", new TextEncoder().encode(pw), "PBKDF2", false, ["deriveBits"]).then(function (k) {
      return crypto.subtle.deriveBits({ name: "PBKDF2", salt: SALT, iterations: 200000, hash: "SHA-256" }, k, 256);
    }).then(function (bits) { return new Uint8Array(bits); });
  }
  function open(raw) {
    return fetch(FILE, { cache: "no-store" }).then(function (r) { if (!r.ok) throw 0; return r.arrayBuffer(); }).then(function (buf) {
      var all = new Uint8Array(buf);
      return crypto.subtle.importKey("raw", raw, "AES-GCM", false, ["decrypt"]).then(function (k) {
        return crypto.subtle.decrypt({ name: "AES-GCM", iv: all.slice(0, 12) }, k, all.slice(12));
      });
    }).then(function (pt) { return JSON.parse(new TextDecoder().decode(pt)); });
  }
  function show(d) {
    box.className = "card"; box.setAttribute("data-exam", "true");
    box.style.border = "1.5px solid #f59e0b"; box.innerHTML = d.html;
    document.dispatchEvent(new Event("pv-sum-show"));
  }
  function hide() { box.className = ""; box.removeAttribute("data-exam"); box.style.border = ""; box.innerHTML = ""; }
  var saved = null;
  try { saved = localStorage.getItem(LS); } catch (e) {}
  if (saved) open(b2u(saved)).then(show).catch(function () {});
  document.addEventListener("keydown", function (e) {
    if (e.key !== "Enter" || e.target !== inp) return;
    var pw = inp.value, own = !inp.classList.contains("pv-k");
    if (own) { e.preventDefault(); inp.value = ""; inp.blur(); }
    if (!pw) { if (own) { try { localStorage.removeItem(LS); } catch (x) {} } hide(); return; }
    derive(pw).then(function (raw) {
      return open(raw).then(function (d) { try { localStorage.setItem(LS, u2b(raw)); } catch (x) {} show(d); });
    }).catch(function () {});
  }, true);
})();
</script>
'''.replace('__CODE__', code) + E
if code in OPEN:
    block = S + '''
<details id="pv-sum-d" style="margin-top:28px;border:1.5px solid #f59e0b;border-radius:14px;overflow:hidden;">
<summary style="cursor:pointer;padding:15px 18px;font-weight:800;">📌 시험장 최종 점검 (누르면 펼쳐짐)</summary>
<div id="pv-sum"></div>
</details>
<script>
/* pv-sum open v1: loaded on first open, so the page itself stays light */
(function () {
  var d = document.getElementById("pv-sum-d"), box = document.getElementById("pv-sum"), got = false;
  d.addEventListener("toggle", function () {
    if (!d.open || got) return;
    got = true; box.textContent = "불러오는 중…";
    fetch("pv/sum___CODE__.json", { cache: "no-cache" }).then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (x) {
      box.setAttribute("data-exam", "true"); box.innerHTML = x.html;
      document.dispatchEvent(new Event("pv-sum-show"));
    }).catch(function () { got = false; box.textContent = "불러오지 못했다. 접었다가 다시 눌러 보자."; });
  });
})();
</script>
'''.replace('__CODE__', code) + E
if S in s:
    s = re.sub(re.escape(S) + r'.*?' + re.escape(E), lambda m: block, s, count=1, flags=re.S)
else:
    i = s.rindex('</main>')
    s = s[:i] + block + '\n' + s[i:]
open(page, 'w', encoding='utf-8', newline='').write(s)
print(page[:8], 'pv-sum', code)
