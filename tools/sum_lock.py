"""Insert (or refresh) the locked exam-room summary card at the bottom of a subject page.

The card holds only a password box; the summary itself lives encrypted in pv/sum_<code>.bin
(built by tools/sum_build.py). The derived key is shared with the private-mnemonic lock
(localStorage kmed_pv_key_v1), so a browser that already unlocked one opens the other too.

usage: python -X utf8 tools/sum_lock.py <page.html> <code> <minutes>
"""
import re, sys
page, code, mins = sys.argv[1], sys.argv[2], sys.argv[3]
s = open(page, encoding='utf-8', newline='').read()
S, E = '<!-- pv-sum:start -->', '<!-- pv-sum:end -->'
block = S + '''
<div class="card" data-exam="true" id="pv-sum" style="margin-top:28px;border:1.5px solid #f59e0b !important;">
<div class="card-header" style="background:rgba(245,158,11,0.12);"><span>🔒 시험장 최종 점검 — 챕터별 핵심 정리 · 기출 체크 (약 __MIN__분)</span></div>
<div class="card-body">
<div id="pv-sum-lock" style="display:flex;gap:8px;align-items:center;flex-wrap:wrap;">
<input aria-label="비밀번호" autocomplete="off" id="pv-sum-k" placeholder="비밀번호" spellcheck="false" style="flex:0 1 220px;padding:7px 10px;border:1px solid rgba(127,127,127,0.45);border-radius:8px;background:transparent;color:inherit;font:inherit;" type="password"/>
<button id="pv-sum-go" style="padding:7px 14px;border-radius:8px;border:1px solid #f59e0b;background:rgba(245,158,11,0.15);color:inherit;font:inherit;cursor:pointer;" type="button">열기</button>
<span id="pv-sum-msg" style="font-size:0.88em;opacity:0.75;">비밀번호를 넣으면 이 기기에서 계속 열린다.</span>
</div>
<div id="pv-sum-body"></div>
</div>
</div>
<script>
/* pv-sum v1: locked exam-room summary, decrypted only with the key */
(function () {
  var FILE = "pv/sum___CODE__.bin", LS = "kmed_pv_key_v1";
  var SALT = new TextEncoder().encode("kmed-pv-salt-v1!");
  var inp = document.getElementById("pv-sum-k"), btn = document.getElementById("pv-sum-go");
  var msg = document.getElementById("pv-sum-msg"), body = document.getElementById("pv-sum-body"), lock = document.getElementById("pv-sum-lock");
  if (!inp || !window.crypto || !crypto.subtle) return;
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
  function show(d) { body.innerHTML = d.html; lock.style.display = "none"; }
  var saved = null;
  try { saved = localStorage.getItem(LS); } catch (e) {}
  if (saved) open(b2u(saved)).then(show).catch(function () {});
  function go() {
    var pw = inp.value; inp.value = "";
    if (!pw) return;
    msg.textContent = "여는 중…";
    derive(pw).then(function (raw) {
      return open(raw).then(function (d) { try { localStorage.setItem(LS, u2b(raw)); } catch (x) {} show(d); });
    }).catch(function () { msg.textContent = "비밀번호가 맞지 않아요."; });
  }
  btn.addEventListener("click", go);
  inp.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); go(); } });
})();
</script>
'''.replace('__CODE__', code).replace('__MIN__', mins) + E
if S in s:
    s = re.sub(re.escape(S) + r'.*?' + re.escape(E), lambda m: block, s, count=1, flags=re.S)
else:
    i = s.rindex('</main>')
    s = s[:i] + block + '\n' + s[i:]
open(page, 'w', encoding='utf-8', newline='').write(s)
print(page[:8], 'pv-sum', code, mins)
