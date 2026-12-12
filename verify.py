#!/usr/bin/env python3
"""Self-verification script for Korean Medicine Masterbook HTML files and index.html.

Checks:
1. Essential closing tags (</main>, </body>, </html>) & <section> presence
2. Balanced <script> tags
3. 0 broken #anchor links
4. 0 missing local relative links (./...)
5. 0 Hanja phrases missing Korean reading (visible HTML + JS string literals; exam stems/options exempt, DEC-009)
6. 0 non-inline or broken <img> sources (allowing empty #lightbox-img placeholder)
7. 0 unmatched CSS classes (excluding classes referenced by JS selectors/logic)
8. Unique per-subject STORE_KEY across all masterbooks (no cross-subject note overwrite)
"""
import re
import sys
from pathlib import Path

CJK = r'\u4E00-\u9FFF\u3400-\u4DBF\uF900-\uFAFF'
HANJA_PHRASE_RE = re.compile(rf'[{CJK}](?:[{CJK}\s·・,，、/+\-~×]*[{CJK}])?')


def strip_non_visible(html: str) -> str:
    s = re.sub(r'<style\b[^>]*>.*?</style>', ' ', html, flags=re.S | re.I)
    s = re.sub(r'<script\b[^>]*>.*?</script>', ' ', s, flags=re.S | re.I)
    s = re.sub(r'<!--.*?-->', ' ', s, flags=re.S)
    return s


def strip_exam_text(html: str) -> str:
    """Exam stems and options keep the original exam wording (Hanja without readings, DEC-009)."""
    html = re.sub(r'<td class="qo">.*?</td>', '', html, flags=re.S)  # option echo in explanation tables (DEC-009)
    html = re.sub(r'<div class="hj2-h">.*?</div>', '', html, flags=re.S)  # Hanja top line; Korean line follows in hj2-k (DEC-027)
    out, i = [], 0
    pat = re.compile(r'<div class="quiz-stem"|<button class="quiz-opt[^"]*"')
    while True:
        m = pat.search(html, i)
        if not m:
            out.append(html[i:])
            return ''.join(out)
        out.append(html[i:m.start()])
        if m.group(0).startswith('<button'):
            e = html.find('</button>', m.end())
            i = len(html) if e == -1 else e + 9
            continue
        j, depth = m.end(), 1
        while depth:
            a, b = html.find('<div', j), html.find('</div>', j)
            if b == -1:
                j = len(html); break
            if a != -1 and a < b:
                depth += 1; j = a + 4
            else:
                depth -= 1; j = b + 6
        i = j


def find_missing_hanja(text: str) -> list[str]:
    missing: list[str] = []
    for m in HANJA_PHRASE_RE.finditer(text):
        after = text[m.end():m.end() + 28]
        before = text[max(0, m.start() - 28):m.start()]
        has_after = bool(re.match(r'\s*[\(\[（][^)\]）]*[가-힣]', after))
        in_paren_after_ko = bool(re.search(r'[가-힣][^\(\[（\n]{0,14}[\(\[（]\s*$', before))
        if not has_after and not in_paren_after_ko:
            missing.append(m.group(0))
    return missing


def check_file(path: Path) -> tuple[list[str], list[str]]:
    issues: list[str] = []
    raw = path.read_text(encoding='utf-8', errors='replace')

    # 1. Closing tags & section presence
    for tag in ('</main>', '</body>', '</html>'):
        if tag not in raw.lower():
            issues.append(f'Missing required closing tag: {tag}')
    sections = re.findall(r'<section\b[^>]*\bid=["\']([^"\']+)["\']', raw, flags=re.I)
    if path.name != 'index.html' and len(sections) == 0:
        issues.append('No <section id="..."> found')

    # 2. Script tag balance
    open_scripts = len(re.findall(r'<script\b[^>]*>', raw, flags=re.I))
    close_scripts = len(re.findall(r'</script>', raw, flags=re.I))
    if open_scripts != close_scripts:
        issues.append(f'Unbalanced <script> tags: open={open_scripts}, close={close_scripts}')

    visible = strip_non_visible(raw)
    styles = '\n'.join(re.findall(r'<style\b[^>]*>(.*?)</style>', raw, flags=re.S | re.I))
    scripts = '\n'.join(re.findall(r'<script\b[^>]*>(.*?)</script>', raw, flags=re.S | re.I))

    # 3. Broken #anchor links
    ids = set(re.findall(r'\bid=["\']([^"\']+)["\']', visible))
    hrefs = re.findall(r'href=["\']#([^"\']+)["\']', visible)
    broken_anchors = [h for h in hrefs if h and h not in ids]
    if broken_anchors:
        issues.append(f'Broken #anchors: {len(broken_anchors)} (e.g. {broken_anchors[:5]})')

    # 4. Relative local file links (for index.html)
    rel_links = re.findall(r'href=["\'](\./[^"\'#?]+)["\']', visible)
    missing_files = [l for l in rel_links if not (path.parent / l).exists()]
    if missing_files:
        issues.append(f'Missing linked files: {missing_files}')

    # 5. Hanja without Korean reading (visible text + script text)
    text_only = re.sub(r'<[^>]+>', ' ', strip_exam_text(visible))
    text_only = re.sub(r'&[a-zA-Z0-9#]+;', ' ', text_only)
    miss_html = find_missing_hanja(text_only)
    if miss_html:
        issues.append(f'Hanja without Korean reading (HTML): {len(miss_html)} (e.g. {miss_html[:12]})')

    miss_js = find_missing_hanja(scripts)
    if miss_js:
        issues.append(f'Hanja without Korean reading (JS): {len(miss_js)} (e.g. {miss_js[:8]})')

    # 6. Non-inline <img> src (allow empty lightbox placeholder img without src or src="")
    bad_imgs = []
    for tag in re.findall(r'<img\b[^>]*>', visible, flags=re.I):
        if 'id="lightbox-img"' in tag or "id='lightbox-img'" in tag:
            continue
        m = re.search(r'\bsrc=["\']([^"\']*)["\']', tag, flags=re.I)
        if not m or not m.group(1).startswith('data:image/'):
            bad_imgs.append(tag[:80])
    if bad_imgs:
        issues.append(f'Non-inline or broken <img>: {len(bad_imgs)} (e.g. {bad_imgs[:3]})')

    # 7. Unmatched CSS classes (not in <style> AND not referenced in <script>)
    css_classes = set(re.findall(r'\.([a-zA-Z_-][a-zA-Z0-9_-]*)', styles))
    html_classes: set[str] = set()
    for m in re.findall(r'\bclass=["\']([^"\']+)["\']', visible):
        for c in m.split():
            html_classes.add(c)
    unmatched = []
    for c in sorted(html_classes - css_classes):
        if c not in scripts:
            unmatched.append(c)
    if unmatched:
        issues.append(f'Unmatched CSS classes: {len(unmatched)} (e.g. {unmatched[:8]})')

    store_keys = re.findall(r'STORE_KEY\s*=\s*["\']([^"\']+)["\']', scripts)
    return issues, store_keys


def main() -> int:
    root = Path(__file__).resolve().parent
    targets = sorted(root.glob('*.html'))
    any_issue = False
    seen_keys: dict[str, str] = {}
    for p in targets:
        issues, store_keys = check_file(p)
        for k in store_keys:
            if k in seen_keys:
                issues.append(f'Duplicate STORE_KEY "{k}" (also in {seen_keys[k]})')
            else:
                seen_keys[k] = p.name
        status = 'PASS' if not issues else 'WARN'
        sk_info = f' | STORE_KEY={store_keys[0]}' if store_keys else ''
        print(f'[{status}] {p.name}{sk_info}')
        for iss in issues:
            any_issue = True
            print(f'   - {iss}')
    return 1 if any_issue else 0


if __name__ == '__main__':
    sys.exit(main())
