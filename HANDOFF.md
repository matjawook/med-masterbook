# HANDOFF.md — 다음 작업자(다른 Claude 계정·에이전트) 인수인계

> 2026-12-10 작성, 2026-12-15 갱신. 새 작업자는 **이 파일 → `CLAUDE.md` → `STATE.md` → `shared/DECISIONS.md`** 순서로 읽고 시작한다.
> **Gemini로 이어받을 때는 `GEMINI.md`부터 읽는다.** 붙여 넣을 최신 프롬프트는 `shared/NEXT_SESSION_PROMPT.md` 맨 위에 있다.
> 비밀번호 같은 개인 정보는 이 레포에 없다. 레포 밖 `C:\Users\wongu\Documents\kmed-private\README_인수인계.md`를 본다.

---

## 0. 새 세션에 붙여 넣을 시작 문장

```
c:\Users\wongu\Documents\kmed-masterbook 작업 이어받아.
HANDOFF.md, CLAUDE.md, STATE.md, shared/DECISIONS.md 먼저 읽고 규칙대로 해.
작업 전 git pull, 수정 후 python -X utf8 verify.py 22 PASS / 0 WARN / 0 FAIL 확인 → STATE.md 이력 1줄 → 커밋(영어)·push까지 묻지 말고 끝내.
답변은 한국어로.
```

---

## 1. 프로젝트 한 줄 요약
- 본과 3학년 2학기 기말 정리본 사이트. 과목마다 HTML 파일 1개이고, 이미지는 전부 base64로 HTML 안에 들어 있다. `main`에 push하면 GitHub Pages로 자동 배포된다.
- 레포: `c:\Users\wongu\Documents\kmed-masterbook` (`origin` = `github.com/matjawook/med-masterbook`, `main`)
- 라이브: `https://matjawook.github.io/med-masterbook/`
- 페이지: `index.html`(포털) + 과목 18개 + 핵심 정리본 `core_obgyn.html` 등. `verify.py`는 **22개 파일**을 검사한다.
  - 실제로 손보는 과목: 간계, 부인과, 비계, 사상, 산과, 소아과, 신경정신, 심계, 안이비인후, 약침학, 재활, 추나, 침구김, 침구이, **폐계**.
    - 폐계는 원래 제외 목록에 있었다. 2026-12-10에 사용자 요청으로 해설과 RC야마 카드를 넣으면서 작업 대상이 됐다.
  - 파일은 있지만 사용자가 요청하기 전에는 손대지 않는 과목: 피부외과, 신계, 방사선.
    - 신계는 12-09에 RC야마를 한 번 반영한 이력이 있다.

## 2. 작업 흐름 (매번 이대로)
1. `git pull`: 다른 에이전트나 자동배포가 올린 최신본 위에서 작업한다 (DEC-016).
2. 수정한다. HTML이 2~3MB라 Python 스크립트로 문자열을 치환하거나 BeautifulSoup을 쓰는 편이 안전하다.
3. `python -X utf8 verify.py`를 실행해 **22개 전부 `[PASS]`이고 FAIL/WARN이 0개**인지 확인한다. 하나라도 FAIL이면 push하지 않는다.
4. `STATE.md`의 `## 3. 최근 변경 이력` 맨 위에 `- \`(이번 커밋)\` — 무엇을 했는지 (\`22 PASS\`)` 1줄을 추가한다.
   - 바로 아래에 있던 기존 `(이번 커밋)`은 직전 커밋 해시로 바꾼다.
5. 필요한 파일만 `git add`한다. **`git add -A` 금지**: 아래 4번의 커밋 금지 파일이 섞인다.
6. 커밋 메시지는 영어로 쓰고 `git push origin main`.
7. 1~3분 뒤 라이브 페이지를 확인한다. `curl`로 새 문자열이 보일 때까지 반복해서 기다린 뒤 브라우저로 본다.
   - Claude 앱의 브라우저 창은 2MB가 넘는 로컬 HTML 파일을 못 연다. **라이브 URL로 확인**한다.
- 사용자는 "배포할까요?" 같은 확인 질문을 싫어한다. 수정부터 배포까지 한 번에 끝낸다.

## 3. 절대 규칙 (어기면 데이터가 깨지거나 사용자가 싫어함)
| 규칙 | 내용 |
|---|---|
| 저장 키 | 과목별 `STORE_KEY`와 침구김 `LS_PFX = "acu_kim_fc_"`는 절대 바꾸지 않는다. 바꾸면 사용자 필기와 메모가 날아간다. |
| 한자 | 본문과 JS 문자열의 한자에는 `漢字(한자)`처럼 독음을 붙여야 한다(verify가 검사). 기출 지문·보기(`.quiz-stem`, `.quiz-opt`, `td.qo`)는 원문 그대로 둔다. |
| 이미지 | 외부 이미지 링크는 금지다. 전부 `data:image/...;base64`로 넣는다. |
| CSS | 새 class를 쓰면 CSS도 반드시 정의한다. verify의 "미매칭 CSS 클래스" 검사에 걸린다. |
| ♥ | 기존 ♥(`rc-h`)는 지우지 않는다. RC야마의 ♥ 개수가 기존 것보다 우선한다 (DEC-020). |
| 침구김 | `DEFAULT_MEMOS` 145개, 플래시카드 `hot`/`#fc-sw`, 4열 표 폭 `12/14/26/48%`를 유지한다. |
| 목차 | `#tocDrawer` 그룹을 누락하지 않는다. `🏆 서포트 기출 N선` 그룹은 다시 넣지 않는다 (DEC-016). |
| 커밋 금지 | `auto_deploy.py`, `자동배포_켜기.bat`, `.agents/state/*`, `private/`, `gemini_edit/` |
| 비밀번호 | 개인 말야마 비밀번호를 레포, 커밋 메시지, STATE에 절대 쓰지 않는다. |

## 4. 사용자 취향 (피드백으로 확정된 것)
- **추가 내용을 별도 박스, 하단 보강표, 새 챕터로 빼지 말 것.** 그 내용이 들어갈 표의 칸 안에 자연스럽게 녹여 쓴다 (DEC-021~023).
- 3개 이상 나열되는 항목은 `sub-tbl` 하위표로 만든다 (`<table class="sub-tbl"><tbody><tr><th class="sub-k">항목</th><td class="sub-v">내용</td></tr>…`).
- 줄글보다 표를 쓴다. 글자가 칸 테두리에 딱 붙어 보이는 것을 싫어한다. 12-10에 전 과목 여백 보정 CSS를 넣었다(`/* spacing polish */` 블록이 각 HTML 끝에 있음).
- 개인 말야마는 **목차·섹션에 보이면 안 된다.** 칸 안에 `🐴` 한 줄로만 나와야 한다.
- 답변은 한국어로 짧게, 커밋은 영어로.

## 5. 개인 말야마 잠금 기능 (DEC-025·026)
- 심계(`pv/sim.bin`, 204개)와 산과(`pv/san.bin`, 87개)에 적용돼 있다. 내용은 AES-GCM으로 암호화돼 레포에 올라가 있다.
- 잠금을 푸는 방법:
  1. 페이지의 `📌 학습 필터` 팝업 안에 거의 투명한 입력칸(`#pv-k`)이 있다.
  2. 여기에 비밀번호를 넣고 Enter를 누르면 각 표 칸에 `<div class="pv-mly">🐴 …</div>`가 붙는다.
  3. 키는 그 브라우저의 `localStorage.kmed_pv_key_v1`에 저장된다. 빈 칸으로 Enter를 누르면 다시 잠긴다.
- 데이터 형식 v2: `{"items":[{"s":"sec-ch1","a":["키워드1","키워드2"],"t":"말야마 문장"}]}`
  - 해당 섹션 안에서 키워드를 전부 포함하는 **가장 안쪽** `td/th/li/p/.sub-v`를 찾아 그 끝에 붙인다.
  - 공백은 무시하고 비교한다.
- 말야마를 수정하는 절차:
  1. 레포 밖 `kmed-private/pv_map.py`를 고친다.
  2. `python -X utf8 pv_map.py`를 실행한다.
  3. `pv_check.py`로 키워드가 칸에 매칭되는지 확인한다.
  4. 비밀번호를 넣고 `tools/pv_build.py`를 실행한다.
  5. `pv/*.bin`을 커밋한다.
  - 자세한 명령은 `kmed-private/README_인수인계.md`에 있다.
- 본문 표 문구를 크게 바꾸면 키워드가 안 맞아서 그 말야마가 조용히 사라진다. 표를 고친 뒤에는 `pv_check.py`를 다시 돌린다.
- PBKDF2 salt `kmed-pv-salt-v1!`, 200000회 반복 값은 페이지 JS와 `pv_build.py`가 같아야 한다. 바꾸지 않는다.
- 예전 방식인 `pv-loader v1`(초록 점선 `.pv-box`, `private/sim_additions.json`)은 12-10에 제거했다. 다시 쓰지 않는다.

## 6. 도구
| 파일 | 용도 |
|---|---|
| `verify.py` | 22개 HTML 무결성 검사. 반드시 `python -X utf8 verify.py`로 실행한다. 윈도우 콘솔 한글 문제 때문이다. |
| `gemini_sync.py` | base64 이미지를 빼서 경량 HTML로 만들고(`pack`), 편집 후 되살린다(`unpack`). 외부 챗에 HTML을 넘길 때 쓴다. |
| `prep_exam.py` | 야마·시험지 PDF를 Gemini에 넣을 수 있는 크기로 합치거나 나눈다. |
| `tools/rc_yama/*` | RC야마 반영 보조 도구: `yama_dump`, `rowgrep`, `cellhtml`, `rowctx`, `apply_spec`. 절차는 `.claude/skills/rc-yama-merge/SKILL.md`에 있다. |
| `tools/rc_yama/specs/*_tables.py` | 과목별 하위표 변환 스펙 (예시로 참고). |
| `tools/core_rebuild.py` | 핵심 정리본 5권(gan chuna sim soa shin)을 한 번에 재빌드한다. 비밀번호 파일을 직접 읽고 출력하지 않는다. `--keep 폴더`로 평문 확인본을 남긴다. |
| `tools/core_build.py`, `tools/core_exam.py` | 정리본 페이지 빌더와 ♥ 기출 줄(단서·답·구별) 생성. 요점 원고는 `kmed-private/core_exam_key_<책>.txt`. |
| `tools/live_check.py` | push한 파일이 라이브에 반영됐는지 해시로 확인한다. |
| `tools/pv_build.py` | 개인 말야마 JSON이나 PDF를 `pv/*.bin`으로 암호화한다. |
| `.claude/agents/yama-reader.md` | 야마 PDF를 읽고 분류하는 서브에이전트 (Sonnet). |
| `.claude/launch.json` | `python -m http.server 8765` 정적 서버. 큰 파일은 브라우저 창에서 안 열릴 수 있다. |

## 7. 남은 작업 / 확인 못 한 것
1. ~~하위표 변환 남은 과목~~ — 2026-12-10 완료(침구김 8·사상 7·산과 6·부인과 4).
   - 기준은 STATE의 `08675b1` 줄에 있다.
   - 침구김 플래시카드와 혈위 pill·암기 칸은 변환에서 제외한다.
2. **폐계 RC야마 카드(`e1cbf5f`)**: 라이브 화면 확인을 못 했다.
3. **여백 보정(`34dcc82`)**: 라이브에서 심계만 봤다. 나머지 과목, 특히 모바일 화면을 한 번 훑어볼 것.
4. **간계 RC야마 보류분**: 변증시치 3형 빈 행, Child-Pugh, CML ♥ (STATE `3447361`).
5. **신계 RC야마 보류분**: 망막병증·신증 단계 (STATE `4d4c071`). 신계는 사용자가 요청할 때만 손댄다.
6. **추나 출제경향**: 공지에는 근막부가 14문항인데 근육은 13개만 적혀 있다. 원문 그대로 13개만 넣었다.

## 8. 함정 모음
- Windows 환경이다. Claude Code의 Bash는 Git Bash이고, 사용자 터미널은 PowerShell 5.1이다(`&&` 대신 `;`).
- 이 환경의 oma 가드가 프로젝트 안에서 `find`나 Grep 도구를 막을 때가 있다. 그럴 땐 Bash의 `grep`/`ls`를 쓴다.
- `auto_deploy.py`가 켜져 있으면 다운로드 폴더의 `kmed_masterbook_*.zip`이 레포를 덮어쓴다.
  - 구버전이 들어올 수 있으니 작업 전에 `git pull`하고 `git log`를 확인한다 (DEC-019).
- Pages 배포는 push 후 30초~3분 걸린다. 확인할 때는 URL에 `?x=랜덤값`을 붙여 캐시를 피한다.
- 큰 HTML을 Read 도구로 통째로 읽지 않는다. 필요한 부분만 `grep -n`과 `sed -n`으로 본다.
