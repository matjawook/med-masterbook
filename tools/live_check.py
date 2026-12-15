"""Wait until GitHub Pages serves the committed version of the given files (compares sha1 with HEAD).

    python -X utf8 tools/live_check.py pv/core_gan.json 간계내과학_기말핵심_기출마스터북.html
"""
import hashlib, subprocess, sys, time, urllib.parse, urllib.request

B = 'https://matjawook.github.io/med-masterbook/'
left = set(sys.argv[1:]) or sys.exit(__doc__)
for _ in range(40):
    for f in sorted(left):
        try:
            live = urllib.request.urlopen(B + urllib.parse.quote(f) + f'?v={time.time()}', timeout=60).read()
        except Exception as e:
            print(f, e); continue
        if hashlib.sha1(live).digest() == hashlib.sha1(subprocess.run(['git', 'show', 'HEAD:' + f], capture_output=True).stdout).digest():
            print('LIVE', f, flush=True); left.discard(f)
    if not left:
        break
    time.sleep(15)
print('not live yet:', sorted(left) if left else 'none')
sys.exit(1 if left else 0)
