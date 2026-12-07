---
name: shared-space-sync
description: 멀티 에이전트(Antigravity, Claude Code, Codex, AI Studio) 간 맥락·지침·작업 상태를 공유 스페이스(CLAUDE.md, STATE.md, shared/)에서 일관되게 읽고 기록하는 프로토콜. 작업 시작 전 상태 로드, 작업 중 명세 준수, 작업 완료 후 보고서 및 STATE.md 갱신에 사용한다.
---

# Shared-Space Sync Protocol

## 1. 작업 시작 전 필수 로드 (Read-Before-Act)
작업을 시작하기 전, 다른 모델이나 이전 세션의 맥락을 잃지 않도록 아래 순서로 읽는다.
1. `CLAUDE.md` — 공통 규칙, 금지 사항, 검증·배포 명령 확인
2. `STATE.md` — 현재 레포 스냅샷, 최근 변경 이력, 대기 작업 확인
3. `shared/DECISIONS.md` — 절대 뒤집지 말아야 할 확정 결정 확인
4. 지정된 작업 명세가 있으면 `shared/TASKS/<TASK_ID>.md` 읽기 (없으면 새 요청을 바로 수행하거나 필요 시 명세 파일 생성)

## 2. 오케스트레이터 역할 (작업 분배 시)
- 워커(Claude Code `claude -p`, Codex `codex exec`, AI Studio, 서브에이전트)를 호출할 때 채팅으로 긴 배경을 반복 설명하지 않는다.
- 대신 `shared/TASKS/<TASK_ID>.md` (`_TEMPLATE.md` 형식)에 목표·대상 파일·완료 기준을 적고, 워커에게는 **파일 경로만** 넘긴다.
- 워커가 완료되면 `shared/REPORTS/<TASK_ID>.md`와 `python verify.py` 결과를 검수한 뒤 `STATE.md`를 갱신한다.

## 3. 워커 역할 (작업 수행 및 보고 시)
1. 작업 시작 시 `shared/TASKS/<TASK_ID>.md`의 `Status`를 `IN_PROGRESS`로 바꾼다.
2. `CLAUDE.md`와 `shared/DECISIONS.md`의 제약 조건을 위반하지 않고 수정한다.
3. HTML 수정 시 반드시 `python verify.py`를 실행해 `13/13 [PASS]`를 확인한다.
4. 작업 완료 시 아래 3가지를 갱신한다:
   - `shared/REPORTS/<TASK_ID>.md` 작성 (`_TEMPLATE.md` 형식)
   - `shared/TASKS/<TASK_ID>.md`의 `Status`를 `DONE` (또는 `BLOCKED`)으로 변경
   - `STATE.md`의 `## 3. 최근 변경 이력` 최상단에 1줄 추가
5. 새로 확정된 구조적 결정이 생기면 `shared/DECISIONS.md`에 1행 추가한다.

## 4. 외부 챗 / Google Drive 연동
- `kmed-sync/` Google Drive 루트의 `CLAUDE.md`와 `STATE.md`가 로컬과 어긋나지 않도록 주요 변경 후 `gdrive mutate update`로 동기화한다.
- 외부 챗(AI Studio / Gemini / Claude 웹)이 수정한 파일은 `kmed-sync/inbox/` + `SYNC_NOW.md` 트리거로 로컬에 자동 반영된다.
