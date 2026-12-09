# STATE.md — 공유 작업 상태판 (Shared State Ledger)

> 모든 에이전트(Antigravity, Claude Code, AI Studio, Gemini/Claude 웹)는 작업 시작 전 이 파일과 `CLAUDE.md`를 먼저 읽고, 작업 완료 후 **최근 변경 이력**과 **현재 상태**를 갱신한다.

## 1. 현재 기준 스냅샷
- **주관 에이전트 (Primary Lead)**: **Claude Code** (HTML 편집·기출/야마 반영·검증·자동 배포 총괄) / 보조: Gemini Web(PDF 추출), Antigravity(폴백·Drive·브라우저)
- **레포지토리**: `c:\Users\wongu\Documents\kmed-masterbook` (`origin/main` = `https://github.com/matjawook/med-masterbook.git`)
- **라이브 포털**: `https://matjawook.github.io/med-masterbook/`
- **검증 상태**: `python verify.py` → `15/15 [PASS]` (`index.html` + 14과목)
- **공유 Drive 루트**: `kmed-sync/` (`https://drive.google.com/drive/folders/1ufzkkeoP7GvLNd6fHP2QEi3hSfC1_Cve`)
  - `kmed-sync/editable/` (`1CnDATjsDuQeKfaNyHPpLiuam5024GCd7`): `gemini_edit/` 12과목 경량 HTML 최신본
  - `kmed-sync/inbox/` (`1zOJ3-B89WqoWX_qPpeSiOvoVC1XqxvOc`): 외부 챗(AI Studio / Gemini / Claude)이 수정한 HTML 및 작업 보고서(`.md`) 업로드 위치
  - `kmed-sync/archive/` (`1wDfF4b9y32tS7GMLJVzlt1CYTgIFjFMD`): 로컬 반영·배포 완료된 `inbox` 파일 보관 위치
  - `CLAUDE.md` Drive ID: `1ow_2zdT56ZKS3GjvbUyGePJLdq4z7en9` / `STATE.md` Drive ID: `1XS99nH_v7LoFcZrwxTpHM84tSa6Cz2bF`

## 2. 확정된 결정 사항 (Do Not Revert)
1. **대상 14과목 유지 (제외 4과목)**: 기존 12과목 + 기출 전용 2과목(`비계내과학`, `약침학`). 피부외과학·신계내과학·폐계내과학·방사선학 4과목은 제외 유지.
2. **스토리지 키 불변**: 모든 과목 `STORE_KEY` 고유값 및 `침구의학김` `LS_PFX = "acu_kim_fc_"` 절대 유지.
3. **한자 한글 병기 의무**: HTML 본문 및 JS 문자열 내 모든 한자는 괄호 한글 독음 병기 필수 (`verify.py` 자동 검사). 예외: 기출 지문·보기는 독음 없음 (DEC-009).
4. **침구의학김 표·플래시카드 보호**:
   - 4열 표 폭 `12% | 14% | 26% | 48%` (`치료혈` 강조) 유지.
   - `DEFAULT_MEMOS` 145개 말야마 암기법, `.fc-fz:not(:focus)` 블러 모드, W9~W13 출제예고(`hot: true`) 및 `#fc-sw` 주차 서브필터 유지.
5. **경량 편집 파이프라인**: 대용량 base64 HTML은 반드시 `gemini_sync.py pack` → 경량 HTML 편집 → `gemini_sync.py unpack` → `verify.py` → `gemini_sync.py deploy` 순으로 반영.

## 3. 최근 변경 이력
- `(이번 커밋)` — 부인과: 자동배포(00:25 matjawook)가 구버전 사본으로 덮어써 사라졌던 맨밑 `06 처방 한눈에 정리`·`07 탕별 변증 색인`, 선지별 해설 표 9개, 표 정리를 a4f1223 기준으로 복구하고 말야마 🐴 인라인 104줄·메모 1회 정리 스크립트를 다시 얹음 (`19/19 [PASS]`). 백업: `private/backup/`, `Downloads/부인과_a4f1223_표포함본_백업.html`. 제미나이 `claude_handoff_backup_18과목.zip`은 구버전 스냅샷(`sec-rx*`·선지 표·간계 중간 섹션 없음)이라 반영하지 않음
- `(이번 커밋)` — 부인과 변증표에서 말야마 🐴 줄이 증상 텍스트와 겹치던 문제 수정(하위 표 높이 auto) (`19/19 [PASS]`)
- `(이번 커밋)` — 부인과 말야마 🐴 줄을 좁은 라벨 칸에서 내용이 넓은 칸(임상증상·핵심 내용 칸 등)으로 이동해 가독성 개선 (`19/19 [PASS]`)
- `(이번 커밋)` — 부인과: 브라우저 메모로만 있던 말야마 30건을 본문 해당 표 행(변증·질환·증상 칸)에 `🐴` 한 마디 인라인(`.mly-inl`)으로 이동, 하단 `💡 말야마 암기팁` 박스 전부 제거. 저장 메모는 첫 접속 시 1회 자동 정리 (`19/19 [PASS]`)
- `(이번 커밋)` — 기출 해설의 선지별 해설을 `선지 | 판정(O/X) | 해설·근거` 표로 변환: 간계 59·방사선 108·부인과 9·비계 66·사상 18·산과 66·소아과 13·신경정신 180·안이비 90·약침 63·추나 80·침구이 6 (총 758문항). 정답 판정은 `data-answer` 기준, 선지별 해설이 서술형으로만 있는 문항·주관식은 그대로 유지. `verify.py`가 `td.qo`(선지 복사 칸)는 DEC-009에 따라 한자 독음 검사에서 제외 (`19/19 [PASS]`)
- `(이번 커밋)` — 간계 중간범위 기출 120문항의 해설을 선지별 표(선지 | O/X 판정 | 해설·근거)로 변경, 종합 해설은 표 위 (`19/19 [PASS]`)
- `(이번 커밋)` — 간계내과학: 카톡 파일 `간계내과학_중간_시험핵심_기출통합.html`(1~7주차 중간 범위, 누적 시험 대비)을 `[중간] M0~M8` 섹션 9개로 추가 — 이론 19카드(불릿 줄글은 `tbl-flat` 표로 변환, 치트시트·부록은 항목별 행으로 분해) + 기출 120문항(기존 기말 문항과 중복 7개 제외, 채점 카드 `mid_N`), 세부목차·빠른이동·점수바(0/195)·변증→처방 정리/탕별 색인 재생성 (`shared/REPORTS/TASK_20261209_GAN_MIDTERM.md`, `19/19 [PASS]`)
- `(이번 커밋)` — 복구: 자동배포 커밋(14ac24e~a9c01d3)이 구버전 파일로 덮어써 사라졌던 표 평탄화·탕별 색인·변증→처방 정리·심계 `pv-loader`를 3-way 병합(base `6f3adfa`, 충돌은 최신본 우선)으로 되살림, 신계·침구김 색인 섹션 재삽입 (`19/19 [PASS]`). 다른 에이전트/자동배포는 반드시 `git pull` 후 작업할 것(DEC-016)
- `(이번 커밋)` — 포털 `index.html` 상단 도구줄에 `🖨️ 인쇄/PDF` 버튼과 인쇄용 CSS(`print-v1`) 추가 (과목 페이지는 기존 버튼 보유) (`19/19 [PASS]`)
- `(이번 커밋)` — 세부목차 `🏆 서포트 기출 10선` 그룹 재삭제(산과·부인과): 자동배포(a9c01d3)가 구버전 파일로 되살린 것으로 추정 (`19/19 [PASS]`)
- `(이번 커밋)` — 포털 `index.html` 정리: 카드의 `N문항` 표기 제거(피부·폐계·약침·비계·방사선), `정리·기출 완료`→`완료`(기출 전용 4과목만 `기출 완료` 유지) (`19/19 [PASS]`)
- `(이번 커밋)` — 심계내과학: 요약본 PDF(9-14) 기반 추가 내용(부족분·말야마)을 브라우저 전용 오버레이로 표시하는 `pv-loader`(localStorage `kmed_private_sim_v1`) 삽입. 실제 내용은 로컬 `private/sim_additions.json`(`.gitignore`, 커밋 금지)에만 보관, 공개 사이트에는 데이터 없음 (`shared/REPORTS/TASK_20261209_PRIVATE_SIM.md`, `19/19 [PASS]`)
- `(이번 커밋)` — (1) 세부목차의 `🏆 서포트 기출 N선` 그룹 삭제(부인과·산과·심계·침구김, 직전 추가분 포함) (2) 과목별 `📋 한방 변증→처방 한눈에 정리`(`#sec-rxsummary`, 처방 가리기 토글) 추가: 간계35·부인과55·사상13·소아과58·심계25·안이비37·폐계5행 — 산과는 기존 말야마 암기표가 같은 역할이라 제외, 탕별 변증 색인 바로 위에 배치 (3) 탕별 색인 오인식 보정(痰飮·關元 등 증상어 제외) (`shared/REPORTS/TASK_20261209_RX_SUMMARY.md`, `19/19 [PASS]`)
- `(이번 커밋)` — 세부목차에 `🏆 서포트 기출` 그룹 추가: 심계내과학 9선·침구의학김 20선 (부인과·산과와 동일 형식, 기출 카드로 바로 이동) (`19/19 [PASS]`)
- `(이번 커밋)` — 과목별 맨 아래 `탕별 변증 색인`(`#sec-rxindex`) 추가 13과목: 처방 → 쓰이는 변증(병증) 모아보기, 겹치는 처방 기준(간계22·부인13·산과20·소아21·심계16·안이비16) / 겹침 적은 과목은 전체 처방(비계7·사상17·신경정신5·신계4·재활3·침구김6·폐계4), 방사선·약침·추나·침구이·피부는 처방 없음으로 제외 (`shared/REPORTS/TASK_20261209_RX_INDEX.md`, `19/19 [PASS]`)
- `(이번 커밋)` — 표 가독성 정비: 2열 표 안의 중첩 세부표(`has-sub-tbl`) 160개를 "소제목 행 + 항목|내용 2열" 평면 표(`tbl-flat`)로 변환(간계13·방사선17·부인14·사상6·산과4·소아24·신경정신16·신계9·심계9·안이비10·재활8·추나7·침구김8·침구이15), 4열 이상 표의 중첩 세부표는 항목명 위·내용 아래로 쌓기, 모바일 좁은 열 최소폭 (`shared/REPORTS/TASK_20261209_TABLE_FLATTEN.md`, `19/19 [PASS]`)
- `(이번 커밋)` — 불릿·기출 박스 줄글(라벨: 내용 / vs 비교) 표 변환: 심계(Q1·Q4·Q5/10·Q7 박스, 치매 약물·신경통·침구치료·유사증후, 뒤쪽/앞쪽 뇌, 虛痺 처방) + 간계 3·사상 1·소아 7·추나 6 불릿 목록, 불릿/기출박스/카드 본문 글자 0.9rem 통일(`ui-v3 font-unify`) (`shared/REPORTS/TASK_20261208_BULLET_TO_TABLE.md`, `15/15 [PASS]`)
- `(이번 커밋)` — 신경정신 교과서 13방 줄글 → 표 변환 (번호/처방/필수 숙지, 빨간색 7방 유지) (`15/15 [PASS]`)
- `(이번 커밋)` — 줄글 변증·처방 나열 → 표 변환 14과목 전수 스캔: 심계 9건(痿證 5형·한방 변증 5형·기출 해설 7건)·소아 1건(성장클리닉 7대 치법)·간계 1건(MCV 감별) 변환, 나머지 11과목 해당 없음 (`shared/REPORTS/TASK_20261208_INLINE_TO_TABLE.md`, `15/15 [PASS]`)
- `(이번 커밋)` — 심계 痲木(마목) 정의·4형 변증 줄글 → 표 변환 (사용자 지적 1건)
- `(이번 커밋)` — 산과 `sec-malyama` 추가: 탕치기 말야마 PDF(9~13주차) 기반 증형·핵심증상·처방·말야마 암기표 88행 + 처방 가리기 토글, 빠른이동·세부목차 연결 (`shared/REPORTS/TASK_20261207_OB_MALYAMA.md`)
- `(이번 커밋)` — 14과목 UI v2: 학습 필터·기출 바로가기 상단바 드롭다운, 세부목차 "기출만 보기", 보기 칸 소형화, 글자 크기 통일, 형광펜 텍스트 노드 단위 마킹(구조 파손 방지), 기출 지문·보기 한글 독음 제거(DEC-009), 포털·과목 상단 문항/도판 수 제거 (`shared/REPORTS/TASK_20261207_UI_V2.md`)
- `(이번 커밋)` — 14과목 기출 정비: 서포트 기출 복원(부인과 10·산과 10·심계 9·침구김 20), 지문 속 선지 카드 → 클릭 채점 객관식 전환(심계 98 □박스화 포함), 배지 과목 접두어 제거·재활 3-2 보완, 사상 연계증례 16세트 최종장 집결, ♥ 앞쪽 이동, 표 변환 9건, 포털 카드 주차만 표시 (`shared/REPORTS/TASK_20261207_EXAM_CLEANUP.md`)
- `(이번 커밋)` — 기출 카드 오류 일괄 수정: 7과목(사상·산과·소아·신경정신·심계·안이비·재활) 선지/정답 파싱 실패로 전부 자가채점형·`정답:` 공란이던 문제를 파서 재작성으로 해결(객관식 즉시채점 복원), 시험지 도판 확대(라이트박스 `#fig-lightbox` 연결) 수정, 누락 도판 5건(추나 2·침구이 3·심계 1 중 Q별 삽입) 보강, 산과 한자 독음 5건 보완 (`15/15 [PASS]`)
- `(이번 커밋)` — 12과목 마스터북 확인문제 전면 제거 → 3-2 기말 선별 실제 기출 세부챕터별 삽입 + 누락 야마/기출 개념 보강(`♥`) + `비계내과학`(76문항)·`약침학`(89문항) 기출 전용 페이지 추가 (`15/15 [PASS]`, `DEC-008`)
- `(이전 커밋)` — 12과목 뒤로가기 스크롤 복원(`nav-history-fix v1`) + 문지르기 지우개(선·형광펜·텍스트메모, ↩️ 되돌리기) 추가, `침구의학김` 브라우저 저장 메모 43개를 `DEFAULT_MEMOS`에 병합(`122 → 145개`, `shared/REPORTS/TASK_20261207_NAV_ERASER_MEMOS.md`)
- `4fcbbdf` — 포털 `index.html` 히어로 마스코트 이미지 교체 (산타 페페 → 새 페페 PNG, base64 인라인 유지, `shared/REPORTS/TASK_20261207_PORTAL_HERO_IMG.md`)
- `1fab0a9` — 프로젝트 주관(Primary Lead)을 Claude Code로 공식 이관, `CLAUDE.md` 자동 배포 기본 파이프라인 고정 (`DEC-007`)
- `ec5848f` — `침구의학김` 플래시카드 출제예고(`hot: true`) Gemini 야마 104p 대조 기반 재선별 반영 (`145 → 65개`, `shared/REPORTS/TASK_20261207_ACU_KIM_HOT.md`)
- `0715ad8` — 다음카페 신규/누락 야마 3건(`안이비인후과학 13주`, `소아과학 11·12주`) 반영, `prep_exam.py` 추가 및 12과목 합본 + 제미나이 안전 분할본(`_gemini_ready`, `<=10MB`) 전체 생성
- `96bd561` — 멀티 에이전트 공유 스페이스(`shared/TASKS`, `shared/REPORTS`, `shared/DECISIONS.md`) 및 `shared-space-sync` 공용 스킬 추가, `CLAUDE.md` 프로토콜 연동
- `e028508` — `STATE.md` 공유 상태판 추가 및 Google Drive `kmed-sync/` 자동 동기화 워크플로우 구축
- `fdf6808` — `CLAUDE.md` 추가 (Claude Code / 멀티 에이전트 공통 규칙 고정)
- `f36d58f` — `gemini_sync.py` 및 `.gitignore` 추가 (무손실 base64 분리/복원/배포 검증 완료)
- `ca6c511` — `침구의학김` W9~W13 빨간색 정리 출제예고 태깅 + `#fc-sw` 주차 서브필터 추가
- `9a90c8a` / `4eaa013` — 12과목 전체 표 리팩터링·컬럼 폭 균형·가독성 개선
- `eee9bc2` — `심계내과학`·`소아과` `#tocDrawer` 01~08 그룹 전체 복구
- `59a13eb` — `침구의학김` 122개 말야마 기본 암기법(`DEFAULT_MEMOS`) 임베드

## 4. 외부 챗 → 로컬 동기화 프로토콜 (수동/요청 시 Antigravity 실행 — 10분 크론 중지됨)
- **업로드 위치**: Google Drive `kmed-sync/inbox` (`1zOJ3-B89WqoWX_qPpeSiOvoVC1XqxvOc`)
- **트리거 조건** (둘 중 하나 충족 시 Antigravity 10분 크론이 자동 실행):
  1. `kmed-sync/inbox`에 **`SYNC_NOW.md`** 파일 업로드 (내부에 커밋 메시지/변경 요약 작성) — **즉시 사용 가능**
  2. 본인(`wongugemini2@gmail.com`)에게 제목 **`[kmed-sync] ...`** 메일 발송 — `gmail` CLI TLS 해결 시 자동 활성화
- **처리 순서**: `inbox` HTML 다운로드 → `gemini_sync.py unpack` + `verify.py` 검증 → 통과 시 `STATE.md` 갱신 + `gemini_sync.py deploy` (`git push`) → 처리 완료 파일을 `kmed-sync/archive` (`1wDfF4b9y32tS7GMLJVzlt1CYTgIFjFMD`)로 이동.

## 5. 대기 중인 작업 (Backlog)
- [x] `kmed-sync` Google Drive 공유 스페이스 동기화 및 자동 감지 크론 활성화
- [x] 멀티 에이전트 공유 스페이스 읽기/쓰기 전용 스킬 구축 (오케스트레이터 ↔ 워커 공통 프로토콜)
- [ ] *(선택)* Windows TLS 인증서(`SEC_E_UNTRUSTED_ROOT`) 해결 후 `gmail` CLI 메일 트리거 활성화
