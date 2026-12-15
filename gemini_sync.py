#!/usr/bin/env python3
"""Gemini 웹/Canvas 편집용 경량 HTML 추출(pack), 원본 재조립(unpack), 배포(deploy) 도구.

사용법:
  python gemini_sync.py pack [과목명]          # base64 이미지를 빼고 gemini_edit/에 경량 HTML 생성
  python gemini_sync.py unpack [과목명]        # gemini_edit/ 수정본에 이미지를 다시 합쳐 원본 반영 + verify
  python gemini_sync.py deploy [커밋메시지]    # verify.py 통과 시 git commit & push origin main
"""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EDIT_DIR = ROOT / "gemini_edit"
ASSETS_DIR = EDIT_DIR / ".assets"

DATA_URI_RE = re.compile(r"data:image/[a-zA-Z0-9.+-]+;base64,[A-Za-z0-9+/=]+")
PLACEHOLDER_FMT = "__GEMINI_IMG_{:03d}__"
BASE_MARK_FMT = "<!-- kmed-base {} -->\n"
BASE_MARK_RE = re.compile(r"\A\ufeff?\s*<!-- kmed-base ([0-9a-f]{40}) -->\r?\n?")


def find_targets(directory: Path, keyword: str | None, include_index: bool = False) -> list[Path]:
    files = sorted(directory.glob("*.html"))
    if not include_index and not keyword:
        files = [f for f in files if f.name != "index.html"]
    if keyword:
        kw = keyword.strip().lower()
        files = [f for f in files if kw in f.name.lower()]
    return files


def cmd_pack(keyword: str | None) -> int:
    targets = find_targets(ROOT, keyword, include_index=bool(keyword))
    if not targets:
        print(f"[ERROR] 일치하는 HTML 파일을 찾지 못했습니다: {keyword!r}")
        return 1

    EDIT_DIR.mkdir(parents=True, exist_ok=True)
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)

    print(f"{'파일명':<36} {'원본':>9} -> {'경량':>9}  {'절감':>6}  이미지")
    print("-" * 78)

    for src in targets:
        raw = src.read_text(encoding="utf-8")
        assets: dict[str, str] = {}
        counter = 0

        def _repl(match: re.Match[str]) -> str:
            nonlocal counter
            counter += 1
            key = PLACEHOLDER_FMT.format(counter)
            assets[key] = match.group(0)
            return key

        light = DATA_URI_RE.sub(_repl, raw)
        # base marker: lets auto_deploy.py 3-way-merge an edit made on an older version
        base = hashlib.sha1(src.read_bytes().replace(b"\r\n", b"\n")).hexdigest()
        light = BASE_MARK_FMT.format(base) + light

        out_html = EDIT_DIR / src.name
        out_assets = ASSETS_DIR / f"{src.stem}.assets.json"
        out_html.write_text(light, encoding="utf-8")
        out_assets.write_text(json.dumps(assets, ensure_ascii=False), encoding="utf-8")

        orig_kb = len(raw.encode("utf-8")) / 1024
        light_kb = len(light.encode("utf-8")) / 1024
        ratio = (1 - light_kb / orig_kb) * 100 if orig_kb > 0 else 0.0
        print(f"{src.name:<36} {orig_kb:7.1f}KB -> {light_kb:7.1f}KB  -{ratio:4.1f}%  {counter}개")

    print("\n[완료] 경량 파일 위치:", EDIT_DIR)
    print("  1) gemini_edit/ 안의 HTML을 Gemini 웹/Canvas에서 수정해 같은 위치에 덮어쓰기")
    print("     (주의: __GEMINI_IMG_001__ 같은 이미지 표시는 지우지 마세요)")
    print("  2) 수정 후: python gemini_sync.py unpack [과목명]")
    return 0


def cmd_unpack(keyword: str | None, force: bool = False) -> int:
    if not EDIT_DIR.exists():
        print("[ERROR] gemini_edit 폴더가 없습니다. 먼저 pack을 실행하세요.")
        return 1

    targets = find_targets(EDIT_DIR, keyword, include_index=True)
    if not targets:
        print(f"[ERROR] gemini_edit에서 일치하는 HTML을 찾지 못했습니다: {keyword!r}")
        return 1

    restored_count = 0
    for edited in targets:
        assets_path = ASSETS_DIR / f"{edited.stem}.assets.json"
        if not assets_path.exists():
            print(f"[SKIP] 이미지 매핑 파일 없음: {edited.name}")
            continue

        light = BASE_MARK_RE.sub("", edited.read_text(encoding="utf-8"), count=1)
        assets: dict[str, str] = json.loads(assets_path.read_text(encoding="utf-8"))

        # 1. 출력 잘림 방지 체크
        low = light.lower()
        missing_tags = [t for t in ("</main>", "</body>", "</html>") if t not in low]
        if missing_tags:
            print(f"[BLOCK] {edited.name}: 필수 닫는 태그 누락 {missing_tags} (Gemini 출력이 중간에 잘렸을 가능성 높음)")
            if not force:
                return 1

        # 2. 이미지 플레이스홀더 유실 방지 체크
        missing_imgs = [k for k in assets if k not in light]
        if missing_imgs:
            print(f"[BLOCK] {edited.name}: 이미지 플레이스홀더 {len(missing_imgs)}개 유실됨: {missing_imgs[:5]}")
            if not force:
                print("        의도적으로 이미지를 삭제한 경우 --force 옵션을 붙여 실행하세요.")
                return 1

        # 3. 이미지 복원
        restored = light
        for key, uri in assets.items():
            restored = restored.replace(key, uri)

        dest = ROOT / edited.name
        dest.write_text(restored, encoding="utf-8")
        restored_count += 1
        print(f"[OK] 재조립 완료: {dest.name} (이미지 {len(assets) - len(missing_imgs)}/{len(assets)}개 복원)")

    if restored_count == 0:
        print("[WARN] 재조립된 파일이 없습니다.")
        return 1

    print("\n[검증] verify.py 실행 중...")
    res = subprocess.run([sys.executable, str(ROOT / "verify.py")], cwd=str(ROOT))
    if res.returncode != 0:
        print("[FAIL] verify.py에서 오류가 발견되었습니다. 위 항목을 수정한 뒤 다시 unpack하세요.")
        return res.returncode

    print("[DONE] 모든 검증을 통과했습니다. 배포하려면: python gemini_sync.py deploy")
    return 0


def cmd_deploy(message: str) -> int:
    print("[1/3] verify.py 실행 중...")
    res = subprocess.run([sys.executable, str(ROOT / "verify.py")], cwd=str(ROOT))
    if res.returncode != 0:
        print("[ABORT] verify.py 실패로 배포를 중단합니다.")
        return res.returncode

    print("[2/3] git add & commit...")
    st = subprocess.run(["git", "status", "--porcelain"], cwd=str(ROOT), capture_output=True, text=True)
    if not st.stdout.strip():
        print("[INFO] 변경된 파일이 없어 커밋/푸시할 내용이 없습니다.")
        return 0

    subprocess.run(["git", "add", "-A"], cwd=str(ROOT), check=True)
    subprocess.run(["git", "commit", "-m", message], cwd=str(ROOT), check=True)

    print("[3/3] git push origin main...")
    push = subprocess.run(["git", "push", "origin", "main"], cwd=str(ROOT))
    if push.returncode != 0:
        print("[ERROR] git push 실패")
        return push.returncode

    print("[DONE] GitHub Pages 배포 푸시 완료!")
    return 0


def main(argv: list[str]) -> int:
    if len(argv) < 2 or argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0

    cmd = argv[1].lower()
    args = argv[2:]

    if cmd == "pack":
        kw = args[0] if args else None
        return cmd_pack(kw)
    if cmd == "unpack":
        force = "--force" in args
        pos = [a for a in args if a != "--force"]
        kw = pos[0] if pos else None
        return cmd_unpack(kw, force=force)
    if cmd == "deploy":
        msg = " ".join(args).strip() or "Update masterbook via Gemini"
        return cmd_deploy(msg)

    print(f"[ERROR] 알 수 없는 명령어: {cmd}\n")
    print(__doc__)
    return 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
