# DECISIONS.md — 확정 결정 로그 (ADR)

> 새 워커가 투입되거나 컨텍스트가 압축되어도 절대 뒤집지 말아야 할 프로젝트 결정 기록.

| 날짜 | ID | 결정 사항 | 이유 |
| :--- | :--- | :--- | :--- |
| 2026-12-06 | DEC-001 | 12과목만 유지, 6과목(피부외과·약침·비계·신계·폐계·방사선) 제외 | 기말 실제 응시·정리 범위 확정 |
| 2026-12-06 | DEC-002 | 모든 과목 `STORE_KEY` 고유값 + `침구의학김` `LS_PFX="acu_kim_fc_"` 불변 | 사용자 브라우저 저장 메모/체크 유실 방지 |
| 2026-12-06 | DEC-003 | `.k-blank` 금지, HTML+JS 모든 한자에 한글 독음 괄호 병기 | `verify.py` 무결성 및 가독성 기준 |
| 2026-12-06 | DEC-004 | 대용량 base64 HTML 외부 챗 편집 시 `gemini_sync.py` 경량화 필수 | 웹 챗/AI Studio 출력 잘림 및 토큰 낭비 방지 |
| 2026-12-07 | DEC-005 | Google Drive `kmed-sync/` + Option A 명시적 트리거(`SYNC_NOW.md` / `[kmed-sync]`) | 의도한 시점에만 검증 후 안전 배포 |
| 2026-12-07 | DEC-006 | 멀티 에이전트 공유 상태는 `CLAUDE.md` + `STATE.md` + `shared/{TASKS,REPORTS,DECISIONS.md}`로 단일 진실 공급원(SSOT) 관리 | 모델 전환·컨텍스트 압축 시 맥락 손실 방지 |
| 2026-12-07 | DEC-007 | 프로젝트 주관(Primary Lead)을 Claude Code로 공식 이관, 수정→검증→상태기록→`git push` 자동 배포를 기본값으로 고정 | 주 작업 토큰 효율 확보 및 무인 배포 정착 (Antigravity는 폴백·Drive·브라우저 보조) |
| 2026-12-07 | DEC-008 | 12과목 같은 페이지 `#앵커` 이동은 `nav-history-fix v1` 스크립트(pushState + 스크롤 위치 저장/복원)로 처리, 지우개는 문지르기 방식(`sm-eraser-cursor`) 유지 | 브라우저 뒤로가기 시 원래 읽던 위치로 복귀 |
