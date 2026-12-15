# CLAUDE.md — DHU22 본과 3학년 2학기 기말 정리본 포털

## 0. 주관 에이전트 및 역할 분담 (Primary Lead: Claude Code)
- **주관 에이전트 (Primary Lead): Claude Code**
  - 본 프로젝트의 **모든 주 작업(HTML 편집, 기출·해설·야마 반영, `♥` 마킹, `prep_exam.py`/`gemini_sync.py`/`verify.py` 실행, `STATE.md`·`shared/REPORTS/` 갱신, `git push origin main` 자동 배포)**을 직접 주관한다.
  - 사용자가 수정 작업을 요청하면 중간에 "배포할까요?" 등을 묻지 말고 **수정 → 경량화(`pack`) → 검증(`verify.py` 22 PASS) → 상태 기록 → 커밋·푸시(자동 배포)**까지 한 번에 끝낸다.
- **대용량 PDF 추출 보조: Gemini Web / AI Studio**
  - `c:\Users\wongu\Downloads\dhu22_finals\_gemini_ready\` 분할 PDF(10MB 이하) 기반 기출·야마 대조 및 구조화 추출 담당.
- **폴백·외부 연동 보조: Antigravity**
  - Claude Code 토큰 소진 시 이어받기, Google Drive(`kmed-sync`) 동기화, 브라우저 자동화(다음카페·제미나이 웹) 필요 시에만 호출.

## 1. 프로젝트 개요
- **로컬 레포**: `c:\Users\wongu\Documents\kmed-masterbook`
- **원격 저장소**: `https://github.com/matjawook/med-masterbook.git` (`origin/main`)
- **라이브 사이트**: `https://matjawook.github.io/med-masterbook/` (GitHub Pages, `main` 브랜치 자동 배포)
- **구조**: 포털 `index.html` + 단일 HTML 파일 기반 12과목 마스터북 (이미지 전부 `data:image/...;base64,...` 인라인 임베드)

## 2. 과목 범위
- **대상 15과목 (현재 완성·유지 대상)**:
  1. `간계내과학_기말핵심_기출마스터북.html`
  2. `부인과_기말핵심_기출마스터북.html`
  3. `사상의학_기말핵심_기출마스터북.html`
  4. `산과_기말핵심_기출마스터북.html`
  5. `소아과_기말핵심_기출마스터북.html`
  6. `신경정신과학_기말핵심_기출마스터북.html`
  7. `심계내과학_기말핵심_기출마스터북.html`
  8. `안이비인후과학_기말핵심_기출마스터북.html`
  9. `재활의학_기말핵심_기출마스터북.html`
  10. `추나의학_기말핵심_기출마스터북.html`
  11. `침구의학김_기말핵심_기출마스터북.html`
  12. `침구의학이_기말핵심_기출마스터북.html`
  13. `비계내과학_기말핵심_기출마스터북.html` *(기출 전용)*
  14. `약침학_기말핵심_기출마스터북.html` *(기출 전용)*
  15. `폐계내과학_기말핵심_기출마스터북.html` *(2026-12-10 사용자 요청으로 작업 대상 편입: 해설·RC야마 카드)*
- **파일은 있으나 요청 전까지 손대지 않는 3과목**: 피부외과학, 신계내과학, 방사선학 (verify 검사 대상에는 포함)
- **인수인계 요약**: 새 작업자는 `HANDOFF.md`부터 읽는다.

## 3. 절대 보존 규칙 (건드리면 안 되는 것)
1. **로컬스토리지 키 변경 금지**:
   - 모든 과목의 `STORE_KEY` 값(과목별 고유값 유지 — 중복 시 노트 덮어쓰기 발생)
   - `침구의학김` 플래시카드 접두사 `LS_PFX = "acu_kim_fc_"`
2. **기존 기능·데이터 보존**:
   - `침구의학김`의 `DEFAULT_MEMOS` (145개 말야마 암기법, 2026-12-07 브라우저 메모 병합), `getMemo(k)` 폴백, `fitMemo(ta)` 자동 높이, `.fc-fz:not(:focus)` 블러 모드 CSS
   - `침구의학김` 플래시카드 `hot: true` (`★ 출제예고`, W9~W13 빨간색 정리 반영) 및 `#fc-sw` (`🔥 출제예고 주차` 서브필터)
   - `침구의학김` 플래시카드 수정 시 본문 표(`9a90c8a` 리팩터링 완료)를 덮어쓰지 말 것
   - 모든 과목 `#tocDrawer` 전체 목차 그룹 누락 금지 (특히 `심계내과학`, `소아과` 01~08 그룹 유지)
3. **금지 패턴**:
   - `.k-blank` 클래스 재도입 금지
   - 한자 단독 표기 금지 — **HTML 본문과 JS 문자열 모두** 한자 뒤 괄호로 한글 독음 필수 병기 (예: `經早(경조)`, `血海(혈해)`). `verify.py`가 자동 검사함. **단, 기출문제 지문·보기(`.quiz-stem`, `.quiz-opt`)는 원문대로 독음 없이 둔다 (DEC-009).**
   - 외부 이미지 링크 금지 — 모든 `<img>`는 `data:image/...;base64,...` 인라인 유지 (`#lightbox-img` 제외).

## 4. 편집·가독성 원칙
- **표 중심·컴팩트 레이아웃**: 긴 줄글보다 비교표/요약표 우선.
- **컬럼 폭 균형**: 핵심 정보(예: `침구의학김` 4열 표는 `12% | 14% | 26% | 48%`로 `치료혈` 비중을 가장 넓게)에 맞춰 가독성 최적화.
- **응답 언어 & 커밋 규칙**:
  - 모든 설명·계획·요약은 **한국어**로 작성 (코드·명령어·파일 경로·에러 원문은 원문 유지).
  - Git 커밋 메시지는 **영어**로 작성.

## 5. 주요 유틸리티
- `verify.py`: 22개 HTML(`index.html` + 18과목 파일 + 정리본 페이지) 무결성 자동 검증
  - 필수 닫힘 태그(`</main>`, `</body>`, `</html>`), `<script>` 짝, `#anchor` 깨짐, 로컬 상대경로, 한자 한글 병기(HTML+JS), 인라인 `<img>`, 미매칭 CSS 클래스, `STORE_KEY` 고유성 검사
- `gemini_sync.py`: 대용량 base64 이미지를 플레이스홀더(`__GEMINI_IMG_NNN__`)로 분리/복원하는 경량 편집 도구 (`gemini_edit/`는 `.gitignore` 처리됨)
  - `python gemini_sync.py pack [과목키워드]` — 경량 HTML 생성 (`gemini_edit/`)
  - `python gemini_sync.py unpack [과목키워드]` — base64 복원 + 자동 `verify.py` 실행
  - `python gemini_sync.py deploy "Commit message"` — `verify.py` 통과 시 `git add -A && commit && push`
- `prep_exam.py`: 야마 합본·제미나이 용량 안전 분할(기본 `<=12MB`, `<=35p`) 및 시험지 분할 도구
  - 원본 야마 경로: `c:\Users\wongu\Downloads\dhu22_finals` (12과목 폴더)
  - 제미나이 투입용 분할본: `c:\Users\wongu\Downloads\dhu22_finals\_gemini_ready`
  - `python prep_exam.py merge-yama [과목키워드]` — 과목별 기말 합본 PDF 생성 + 12MB 초과 시 자동 분할
  - `python prep_exam.py split-exam <과목키워드> <시험지.pdf>` — 대용량 시험지 PDF를 제미나이 투입 크기(`<=12MB`, `<=25p`)로 자동 분할해 해당 과목 야마·경량 HTML과 함께 작업 패키지 구성

## 5-1. 기출문제·해설 반영 및 `♥` 표시 규칙
- 시험지 텍스트 추출 → 야마 비교(시험범위·누락 파악) → 해설지 작성 후 HTML에 반영할 때:
  1. 기출문제 및 해설을 해당 과목 HTML에 추가한다.
  2. 기존 정리 내용 중 기출로 출제된 핵심 포인트에 **`♥`** 표시를 추가한다.
  3. 야마/기출에는 있으나 사이트 HTML에 누락된 내용은 새로 추가하고 **`♥`** 표시를 붙인다.
  4. **3단 릴레이 원칙**: Gemini/AI Studio(방식 B, Drive `kmed-sync`) → 토큰 소진 시 `kmed-sync/inbox/`에 중간 산출물(`.md`/HTML) 저장 → Claude Code 이어받기 → 필요 시 Antigravity 마무리·배포.

## 5-2. RC야마 반영 (DEC-022·DEC-023)
- 사용자가 RC야마/야마 PDF 반영을 요청하면 **`.claude/skills/rc-yama-merge/SKILL.md`를 먼저 읽고 그대로 따른다.**
- 역할 분담: 야마 읽기·분류(중복/신규/충돌) = `yama-reader` 서브에이전트(Sonnet, `.claude/agents/yama-reader.md`) → 브리프 검토·HTML 작성·검증·배포 = 메인 모델(Opus).
- 핵심: 자동 유사도 배치 금지, 내용을 이해해 해당 칸 문장에 녹여 쓰기, 각주 번호·별도 박스 금지, ♥ 유지, 충돌 시 야마 우선, 3개 이상 병렬 항목은 `sub-tbl` 하위표.
- 도구: `tools/rc_yama/` (`yama_dump.py`, `rowgrep.py`, `cellhtml.py`, `rowctx.py`, `apply_spec.py`, `specs/` 예시).

## 6. 검증 및 자동 배포 워크플로우 (Windows PowerShell 5.1 기준)
- **자동 배포 기본값**: Claude Code는 HTML 수정 완료 후 사용자 재확인 없이 아래 파이프라인을 끝까지 자동 실행한다.
- **절대 조건**: 반드시 `python verify.py`에서 **22 PASS / 0 WARN / 0 FAIL**를 확인한 뒤에만 커밋·푸시한다. 하나라도 `FAIL`이면 push를 중단하고 원인을 수정해 재검증한다.
- 레포 로컬 Git 인증(`credential.https://github.com.username = wongugemini2-alt`)이 설정되어 있어 `git push origin main`이 비대화형으로 바로 동작한다.
- PowerShell 5.1 환경에서는 `&&` 대신 `;`를 사용하고 `$LASTEXITCODE`를 확인한다.

```powershell
cd c:\Users\wongu\Documents\kmed-masterbook
python gemini_sync.py pack <수정한과목키워드>
python verify.py
git status -s
git add -A
git commit -m "Describe change in English"
git push origin main
```

## 7. 멀티 에이전트 공유 스페이스 프로토콜 (필수)
이 레포는 Antigravity, Claude Code, Codex, AI Studio가 번갈아 작업하는 **공유 스페이스**다. 컨텍스트가 압축되거나 새 워커가 투입되어도 맥락 손실이 없도록 `.claude/skills/shared-space-sync/SKILL.md`를 따른다:
1. **작업 시작 전 필수 읽기**: `STATE.md` → `shared/DECISIONS.md` → (지정된 작업이 있으면) `shared/TASKS/<TASK_ID>.md`
2. **작업 완료 후 필수 기록**:
   - `shared/TASKS/<TASK_ID>.md` 기반 작업이었다면 `Status`를 `DONE`으로 바꾸고 `shared/REPORTS/<TASK_ID>.md` 작성
   - `STATE.md`의 `## 3. 최근 변경 이력` 최상단에 1줄 추가
   - 새로 확정된 규칙·결정이 있으면 `shared/DECISIONS.md`에 1행 추가
3. **금지**: 채팅 요약에만 결과를 남기고 `STATE.md` / `shared/REPORTS/`를 갱신하지 않은 채 종료하지 않는다.
