# REPORT: TASK_20261207_PORTAL_HERO_IMG — 포털 히어로 마스코트 이미지 교체

- **Worker**: `claude`
- **Completed At**: `2026-12-07 KST`
- **Result**: `DONE`
- **Commit / Verification**: `STATE.md 최근 변경 이력 참조` / `verify.py 13/13 PASS`

## 1. 변경 요약
- `index.html` `.hero-media` 내 유일한 `<img>`(산타 모자 페페, JPEG)를 사용자 제공 페페 PNG(54KB)로 교체.
- `data:image/png;base64,...` 인라인 임베드 유지, `alt`·CSS(`object-fit: cover`) 변경 없음.
- 12과목 HTML 미수정 (과목 파일이 아니므로 `gemini_sync.py pack` 생략).

## 2. 새로 확정된 결정 / 주의사항
- 없음

## 3. 남은 작업 / 블로커
- 없음
