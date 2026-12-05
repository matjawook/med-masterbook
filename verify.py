#!/usr/bin/env python3
"""Self-verification script for Korean Medicine Masterbook HTML files and index.html."""
import os
import re
import sys
from pathlib import Path

HANJA_RE = re.compile(r'[\u4E00-\u9FFF\u3400-\u4DBF\uF900-\uFAFF]+')


def strip_non_visible(html: str) -> str:
    s = re.sub(r'<style\b[^>]*>.*?</style>', ' ', html, flags=re.S | re.I)
    s = re.sub(r'<script\b[^>]*>.*?</script>', ' ', s, flags=re.S | re.I)
    s = re.sub(r'<!--.*?-->', ' ', s, flags=re.S)
    return s


def check_file(path: Path) -> list[str]:
    issues: list[str] = []
    raw = path.read_text(encoding='utf-8', errors='replace')

    # 1. Script tag balance
    open_scripts = len(re.findall(r'<script\b[^>]*>', raw, flags=re.I))
    close_scripts = len(re.findall(r'</script>', raw, flags=re.I))
    if open_scripts != close_scripts:
        issues.append(f'Unbalanced <script> tags: open={open_scripts}, close={close_scripts}')

    # 2. Broken #anchor links
    visible = strip_non_visible(raw)
    ids = set(re.findall(r'\bid=["\']([^"\']+)["\']', visible))
    hrefs = re.findall(r'href=["\']#([^"\']+)["\']', visible)
    broken_anchors = [h for h in hrefs if h not in ids]
    if broken_anchors:
        issues.append(f'Broken #anchors: {len(broken_anchors)} (e.g. {broken_anchors[:5]})')

    # 3. Relative local file links (for index.html)
    rel_links = re.findall(r'href=["\'](\./[^"\'#?]+)["\']', visible)
    missing_files = [l for l in rel_links if not (path.parent / l).exists()]
    if missing_files:
        issues.append(f'Missing linked files: {missing_files}')

    # 4. Hanja without adjacent Korean reading in parentheses
    text_only = re.sub(r'<[^>]+>', ' ', visible)
    missing_hanja = []
    for m in HANJA_RE.finditer(text_only):
        after = text_only[m.end():m.end() + 24]
        if not re.match(r'\s*\([^)]*[가-힣][^)]*\)', after):
            missing_hanja.append(m.group(0))
    if missing_hanja:
        issues.append(f'Hanja without Korean reading: {len(missing_hanja)} (e.g. {missing_hanja[:8]})')

    # 5. Broken or external img src
    img_srcs = re.findall(r'<img\b[^>]*\bsrc=["\']([^"\']*)["\']', visible, flags=re.I)
    bad_imgs = [s for s in img_srcs if not s.startswith('data:image/')]
    if bad_imgs:
        issues.append(f'Non-inline <img> src: {len(bad_imgs)} (e.g. {bad_imgs[:3]})')

    return issues


def main() -> int:
    root = Path(__file__).resolve().parent
    targets = sorted(root.glob('*.html'))
    any_issue = False
    for p in targets:
        issues = check_file(p)
        status = 'PASS' if not issues else 'WARN'
        print(f'[{status}] {p.name}')
        for iss in issues:
            any_issue = True
            print(f'   - {iss}')
    return 1 if any_issue else 0


if __name__ == '__main__':
    sys.exit(main())
