"""Build an encrypted private-notes blob (pv/<name>.bin) from a PDF or an entries JSON.

JSON input (v2): {"items": [{"s": "sec-id", "a": ["keyword", ...], "t": "text"}]} -> the page
script appends each text with a horse tag inside the deepest cell of section s containing all keywords.

Pages are rendered to grayscale JPEG and packed as JSON, then encrypted with
AES-256-GCM using a key derived by PBKDF2-SHA256 (salt/iterations below must
match PV_SALT / PV_ITER in the page script). The password is never stored in
the repo: pass it with --pw or the KMED_PV_PW environment variable.

usage: python -X utf8 tools/pv_build.py <pdf> <out.bin> [--title T] [--dpi 130] [--pw PW]
"""
import argparse, base64, json, os, sys
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

PV_SALT = b'kmed-pv-salt-v1!'  # 16 bytes, same as page script
PV_ITER = 200000

ap = argparse.ArgumentParser()
ap.add_argument('pdf'); ap.add_argument('out')
ap.add_argument('--title', default='')
ap.add_argument('--dpi', type=int, default=130)
ap.add_argument('--pw', default=os.environ.get('KMED_PV_PW', ''))
a = ap.parse_args()
if not a.pw:
    sys.exit('password required (--pw or KMED_PV_PW)')

if a.pdf.lower().endswith('.json'):
    # v2: inline entries {"items": [{"s": sectionId, "a": [keywords], "t": text}]}
    d = json.load(open(a.pdf, encoding='utf-8'))
    pages = d['items']
    payload = json.dumps(d, ensure_ascii=False).encode()
else:
    import fitz
    doc = fitz.open(a.pdf)
    pages = []
    for p in doc:
        pm = p.get_pixmap(dpi=a.dpi, colorspace=fitz.csGRAY)
        pages.append(base64.b64encode(pm.tobytes('jpg', jpg_quality=62)).decode())
    payload = json.dumps({'title': a.title, 'pages': pages}).encode()

key = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=PV_SALT, iterations=PV_ITER).derive(a.pw.encode())
iv = os.urandom(12)
ct = AESGCM(key).encrypt(iv, payload, None)
os.makedirs(os.path.dirname(a.out) or '.', exist_ok=True)
open(a.out, 'wb').write(iv + ct)
print(a.out, len(pages), 'items/pages', (len(ct) + 12) // 1024, 'KB')
