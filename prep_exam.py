#!/usr/bin/env python3
"""Yama PDF merger & Gemini-safe size/page splitter for DHU22 Masterbooks.

Usage:
  python prep_exam.py merge-yama [subject_keyword] [--max-mb 12] [--max-pages 40]
  python prep_exam.py split-exam <subject_keyword> <exam_pdf_path> [--max-mb 12] [--max-pages 25]

Features:
- Merges per-subject weekly yama PDFs in natural week order (9주차 -> 10주차 -> ... -> 14주차 -> 기타)
  into `<과목명>_기말_합본.pdf` inside `c:\\Users\\wongu\\Downloads\\dhu22_finals\\<과목폴더>`.
- Produces Gemini Web / AI Studio safe copies in `_gemini_ready\\<과목폴더>\\` by measuring actual
  serialized PDF bytes so no single chunk exceeds `--max-mb` (default 12 MB) or `--max-pages`.
- Splits huge exam PDFs into Gemini-safe chunks and bundles them with the subject's ready yama
  PDFs and lightweight HTML into `gemini_edit\\exam_work\\<과목폴더>\\`.
"""
from __future__ import annotations

import argparse
import re
import shutil
import sys
from pathlib import Path

import pymupdf as fitz  # PyMuPDF

REPO_ROOT = Path(__file__).resolve().parent
YAMA_ROOT = Path(r"c:\Users\wongu\Downloads\dhu22_finals")
READY_ROOT = YAMA_ROOT / "_gemini_ready"
GEMINI_EDIT = REPO_ROOT / "gemini_edit"

SUBJECT_MAP = {
    "1_간계내과학": ("간계내과학", "간계내과학_기말핵심_기출마스터북.html"),
    "2_추나의학": ("추나의학", "추나의학_기말핵심_기출마스터북.html"),
    "3_침구의학김": ("침구의학(김)", "침구의학김_기말핵심_기출마스터북.html"),
    "4_안이비인후과학": ("안이비인후과학", "안이비인후과학_기말핵심_기출마스터북.html"),
    "5_재활의학": ("재활의학", "재활의학_기말핵심_기출마스터북.html"),
    "6_신경정신과학": ("신경정신과학", "신경정신과학_기말핵심_기출마스터북.html"),
    "7_사상의학": ("사상의학", "사상의학_기말핵심_기출마스터북.html"),
    "8_침구의학이": ("침구의학(이)", "침구의학이_기말핵심_기출마스터북.html"),
    "9_부인과": ("부인과", "부인과_기말핵심_기출마스터북.html"),
    "10_산과": ("산과", "산과_기말핵심_기출마스터북.html"),
    "11_심계내과학": ("심계내과학", "심계내과학_기말핵심_기출마스터북.html"),
    "12_소아과학": ("소아과학", "소아과_기말핵심_기출마스터북.html"),
}


def natural_week_key(path: Path) -> tuple[int, int, str]:
    name = path.name
    m = re.search(r"(\d+)\s*주차", name)
    if m:
        return (0, int(m.group(1)), name)
    if "녹화" in name:
        return (1, 0, name)
    if "실습" in name:
        return (1, 1, name)
    if "영상" in name:
        return (1, 2, name)
    return (2, 0, name)


def resolve_subjects(keyword: str | None) -> list[str]:
    if not keyword:
        return list(SUBJECT_MAP.keys())
    kw = keyword.strip().lower()
    matches = [
        folder
        for folder, (label, html) in SUBJECT_MAP.items()
        if kw in folder.lower() or kw in label.lower() or kw in html.lower()
    ]
    if not matches:
        print(f"[ERROR] No subject matched keyword: {keyword}", file=sys.stderr)
        sys.exit(1)
    return matches


def split_pdf_safe(
    src_pdf: Path,
    out_dir: Path,
    stem: str,
    max_mb: float = 10.0,
    max_pages: int = 120,
) -> list[Path]:
    """Split src_pdf using actual merged chunk byte sizes so every chunk is <= max_mb and <= max_pages."""
    out_dir.mkdir(parents=True, exist_ok=True)
    max_bytes = int(max_mb * 1024 * 1024)

    doc = fitz.open(src_pdf)
    total_pages = len(doc)
    src_size = src_pdf.stat().st_size

    if src_size <= max_bytes and total_pages <= max_pages:
        dest = out_dir / f"{stem}.pdf"
        doc.close()
        if src_pdf.resolve() != dest.resolve():
            shutil.copy2(src_pdf, dest)
        return [dest]

    # Recursively bisect any range that exceeds max_pages or actual serialized max_bytes
    final_ranges: list[tuple[int, int]] = []

    def split_range(p0: int, p1: int) -> None:
        count = p1 - p0 + 1
        if count > max_pages:
            mid = p0 + count // 2 - 1
            split_range(p0, mid)
            split_range(mid + 1, p1)
            return
        part = fitz.open()
        part.insert_pdf(doc, from_page=p0, to_page=p1)
        data = part.tobytes(garbage=3, deflate=True)
        part.close()
        if len(data) <= max_bytes or count == 1:
            final_ranges.append((p0, p1))
        else:
            mid = p0 + count // 2 - 1
            split_range(p0, mid)
            split_range(mid + 1, p1)

    split_range(0, total_pages - 1)

    outputs: list[Path] = []
    for idx, (p0, p1) in enumerate(final_ranges, 1):
        out_path = out_dir / f"{stem}_part{idx:02d}_p{p0+1}-{p1+1}.pdf"
        part = fitz.open()
        part.insert_pdf(doc, from_page=p0, to_page=p1)
        part.save(out_path, garbage=3, deflate=True)
        part.close()
        outputs.append(out_path)

    doc.close()
    return outputs


def cmd_merge_yama(keyword: str | None, max_mb: float, max_pages: int) -> None:
    folders = resolve_subjects(keyword)
    READY_ROOT.mkdir(parents=True, exist_ok=True)

    for folder in folders:
        label, _ = SUBJECT_MAP[folder]
        subj_dir = YAMA_ROOT / folder
        if not subj_dir.exists():
            print(f"[SKIP] Missing dir: {subj_dir}")
            continue

        pdfs = sorted(
            [
                p
                for p in subj_dir.glob("*.pdf")
                if "합본" not in p.name and "_part" not in p.name
            ],
            key=natural_week_key,
        )
        if not pdfs:
            print(f"[SKIP] No source PDFs in {folder}")
            continue

        merged_path = subj_dir / f"{label}_기말_합본.pdf"
        merged = fitz.open()
        for p in pdfs:
            with fitz.open(p) as sub:
                merged.insert_pdf(sub)
        total_pages = len(merged)
        merged.save(merged_path, garbage=3, deflate=True)
        merged.close()

        merged_mb = merged_path.stat().st_size / (1024 * 1024)

        # Clean old ready chunks for this subject before regenerating
        ready_subj_dir = READY_ROOT / folder
        if ready_subj_dir.exists():
            for old_pdf in ready_subj_dir.glob("*.pdf"):
                old_pdf.unlink()
        chunks = split_pdf_safe(
            merged_path,
            ready_subj_dir,
            stem=f"{label}_기말_합본",
            max_mb=max_mb,
            max_pages=max_pages,
        )
        chunk_desc = ", ".join(
            f"{c.name} ({c.stat().st_size / (1024*1024):.1f}MB)" for c in chunks
        )
        print(
            f"[OK] {folder}: {len(pdfs)} files -> {merged_path.name} "
            f"({total_pages}p, {merged_mb:.2f}MB) | Gemini-ready({len(chunks)}): {chunk_desc}"
        )


def cmd_split_exam(keyword: str, exam_pdf: Path, max_mb: float, max_pages: int) -> None:
    if not exam_pdf.exists():
        print(f"[ERROR] Exam PDF not found: {exam_pdf}", file=sys.stderr)
        sys.exit(1)
    folders = resolve_subjects(keyword)
    if len(folders) != 1:
        print(f"[ERROR] Ambiguous subject keyword '{keyword}': {folders}", file=sys.stderr)
        sys.exit(1)

    folder = folders[0]
    label, html_name = SUBJECT_MAP[folder]
    work_dir = GEMINI_EDIT / "exam_work" / folder
    work_dir.mkdir(parents=True, exist_ok=True)

    exam_chunks = split_pdf_safe(
        exam_pdf,
        work_dir,
        stem=f"{label}_시험지",
        max_mb=max_mb,
        max_pages=max_pages,
    )
    print(f"[OK] Split exam PDF into {len(exam_chunks)} chunk(s) in {work_dir}:")
    for c in exam_chunks:
        print(f"  - {c.name} ({c.stat().st_size / (1024*1024):.2f} MB)")

    # Copy Gemini-ready yama PDFs and lightweight HTML into the same work package
    ready_subj_dir = READY_ROOT / folder
    if ready_subj_dir.exists():
        for yp in sorted(ready_subj_dir.glob("*.pdf")):
            shutil.copy2(yp, work_dir / yp.name)
            print(f"  + yama: {yp.name} ({yp.stat().st_size / (1024*1024):.2f} MB)")

    light_html = GEMINI_EDIT / html_name
    if light_html.exists():
        shutil.copy2(light_html, work_dir / html_name)
        print(f"  + html: {html_name} ({light_html.stat().st_size / 1024:.1f} KB)")


def main() -> None:
    parser = argparse.ArgumentParser(description="Yama merger & Gemini-safe PDF splitter")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_merge = sub.add_parser("merge-yama", help="Merge weekly yama PDFs and create Gemini-safe chunks")
    p_merge.add_argument("keyword", nargs="?", default=None, help="Optional subject filter")
    p_merge.add_argument("--max-mb", type=float, default=10.0, help="Max MB per Gemini chunk (default: 10)")
    p_merge.add_argument("--max-pages", type=int, default=120, help="Max pages per Gemini chunk (default: 120)")

    p_split = sub.add_parser("split-exam", help="Split a large exam PDF and bundle with yama + light HTML")
    p_split.add_argument("keyword", help="Subject keyword")
    p_split.add_argument("exam_pdf", type=Path, help="Path to the exam PDF")
    p_split.add_argument("--max-mb", type=float, default=10.0, help="Max MB per chunk (default: 10)")
    p_split.add_argument("--max-pages", type=int, default=30, help="Max pages per chunk (default: 30)")

    args = parser.parse_args()
    if args.cmd == "merge-yama":
        cmd_merge_yama(args.keyword, args.max_mb, args.max_pages)
    elif args.cmd == "split-exam":
        cmd_split_exam(args.keyword, args.exam_pdf, args.max_mb, args.max_pages)


if __name__ == "__main__":
    main()
