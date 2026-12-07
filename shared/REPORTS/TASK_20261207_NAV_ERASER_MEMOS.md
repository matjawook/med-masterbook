# REPORT: TASK_20261207_NAV_ERASER_MEMOS — 뒤로가기 수정 · 지우개 개선 · 침구김 메모 사이트 저장

- **Worker**: `claude`
- **Completed At**: `2026-12-07 KST`
- **Result**: `DONE`
- **Commit / Verification**: `STATE.md 최근 변경 이력 참조` / `verify.py 13/13 PASS`

## 1. 변경 요약
- **뒤로가기 (12과목)**: `↗`·목차 등 같은 페이지 `#앵커` 클릭 후 브라우저 뒤로가기 시 맨 위 근처로 튀던 문제 수정. `</body>` 앞 `nav-history-fix v1` 스크립트가 클릭 직전 스크롤 위치를 history state에 저장하고 `popstate`에서 복원. 로컬 테스트: y=11337 → 링크 이동(y=7336) → 뒤로가기 y=11337 복귀, 앞으로가기 정상.
- **지우개 (12과목)**: 기존 "얇은 선 정확히 클릭" 방식 → 문지르기(반경 14px) 방식. 펜 선·형광펜·텍스트 메모 모두 지움, 빨간 원형 커서 표시, `↩️`로 마지막 지우기 되돌리기(펜 실행취소와 시간순 구분). 기존 클릭 삭제도 유지.
- **침구의학김 메모**: 사용자 Chrome `acu_kim_fc_memos`(43개, SHA-256 일치 확인)를 `DEFAULT_MEMOS`에 병합 — 신규 23 · 수정본 덮어쓰기 19 · 동일 1 → 총 145개. 저장소 없는 새 브라우저에서 표시 확인.
- `STORE_KEY`, `LS_PFX = "acu_kim_fc_"`, base64 이미지 불변. `index.html`은 미수정.

## 2. 새로 확정된 결정 / 주의사항
- `DEC-008` 추가 (nav-history-fix 및 문지르기 지우개 유지).
- 기존 브라우저 localStorage 메모가 있으면 여전히 그 값이 우선(`getMemo` 폴백 구조 그대로).

## 3. 남은 작업 / 블로커
- 없음
