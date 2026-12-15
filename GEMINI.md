# GEMINI.md — Gemini(CLI·Antigravity·AI Studio)가 이 레포를 이어받을 때

> Gemini CLI와 Antigravity는 이 파일을 자동으로 읽는다. 마지막 갱신: 2026-12-15 (Claude Code가 토큰 문제로 넘김).
> **응답은 한국어, 커밋 메시지는 영어.** 사용자는 “배포할까요?” 같은 확인 질문을 싫어한다. 수정부터 배포까지 한 번에 끝낸다.

## 0. 시작할 때 읽는 순서
1. 이 파일
2. `HANDOFF.md`: 프로젝트 구조, 도구, 함정
3. `STATE.md`의 `## 3. 최근 변경 이력`: 위에서 10줄 정도
4. `shared/DECISIONS.md`: 뒤집으면 안 되는 결정
5. `shared/NEXT_SESSION_PROMPT.md`: 지금 진행 중인 일과 작업 종류별 절차
6. 레포 밖 `C:\Users\wongu\Documents\kmed-private\README_인수인계.md`: 비공개 원고 위치와 빌드 명령

`CLAUDE.md`의 규칙도 그대로 적용된다. “Claude Code가 주관”이라는 문구는 지금은 “이어받은 작업자”로 읽는다.

## 1. 한 줄 요약
- 본과 3학년 2학기 기말 정리본 사이트다. `main`에 push하면 GitHub Pages(`https://matjawook.github.io/med-masterbook/`)로 자동 배포된다.
- 과목마다 큰 HTML 파일이 하나씩 있다(이미지는 base64). 따로 **핵심 정리본** 페이지 `core_obgyn.html?b=<책>`이 있다.
  - 책은 `obgyn`(부인과·산과), `gan`, `chuna`, `sim`, `soa`, `shin`이다.
  - 공개: `pv/core_<책>.json` (간계·추나·소아·신계)
  - 잠금: `pv/core_sim.bin`, `pv/core_obgyn.bin` (심계, 부인과·산과)

## 2. 절대 규칙
| 규칙 | 내용 |
|---|---|
| 비밀번호 | `kmed-private/말야마_비밀번호.txt`의 내용은 **화면·로그·커밋·STATE에 절대 쓰지 않는다**. 빌드 스크립트가 알아서 읽는다. |
| kmed-private | 레포 밖 폴더다. **절대 커밋하지 않는다.** 평문 요점·말야마·노트 원고는 여기에만 둔다. |
| git add | 바꾼 파일만 이름을 적어 add한다. **`git add -A` 금지**(`gemini_sync.py deploy`도 `-A`를 쓰므로 쓰지 않는다). 다음은 커밋하지 않는다: `.agents/state/*`, `private/`, `gemini_edit/`, `auto_deploy.py`, `자동배포_켜기.bat`. |
| 검증 | `python -X utf8 verify.py` 결과가 **22 PASS / 0 WARN / 0 FAIL**일 때만 push한다. |
| 저장 키 | `STORE_KEY`, `LS_PFX`, `core_ox_<책>_v1`, `core_hl_<책>_v1`, 기출 문항 id(`exam_12`, `mid_30` 등), 정리본 소단원 id는 바꾸지 않는다. 바꾸면 사용자 필기·체크가 사라진다. |
| 한자 | 본문 한자 뒤에는 `漢字(한자)`처럼 독음을 붙인다. 기출 지문·보기(`.quiz-stem`, `.quiz-opt`, `td.qo`)는 원문 그대로 둔다. |
| 이미지 | 외부 이미지 링크는 금지다. base64로만 넣는다. |
| 편집 방식 | 새 내용은 별도 박스나 새 챕터로 빼지 않고 해당 표 칸에 녹여 쓴다. 3개 이상 나열하면 `sub-tbl`로 만든다. 새 이모지·RC 라벨은 쓰지 않는다. |
| 큰 파일 | HTML이 2~3MB다. 통째로 읽거나 출력하지 않는다. Python으로 필요한 부분만 찾아 고친다. 복잡한 정규식은 멈출 수 있다. |

## 3. 수정 → 배포 파이프라인 (Windows, PowerShell에서는 `;`로 잇는다)
```
git pull
# 고치기
python -X utf8 tools/core_rebuild.py <책…|all>     # 과목 본문이나 정리본 원고를 바꿨을 때 (gan chuna sim soa shin)
python -X utf8 gemini_sync.py pack <과목키워드>     # HTML을 고친 과목마다
python -X utf8 verify.py                            # 22 PASS / 0 / 0
# STATE.md "## 3. 최근 변경 이력" 맨 위에 1줄 추가 (날짜 작업자: 무엇을)
git add <바꾼 파일만>
git commit -m "English message" -m "Generated with oh-my-agent" -m "Co-Authored-By: First Fluke <our.first.fluke@gmail.com>"
git push origin main
python -X utf8 tools/live_check.py <push한 파일…>   # 전부 LIVE가 뜰 때까지 기다린다
```
- `tools/core_rebuild.py`는 비밀번호 파일을 직접 읽는다. 결과로 `pv/core_<책>.*`, `pv/sum_sim.bin`, 과목 HTML의 정리본 버튼이 바뀐다.
- 심계 `.bin`은 내용이 같아도 암호화할 때마다 바이트가 바뀐다. 심계를 고치지 않았다면 `git checkout -- pv/core_sim.bin pv/sum_sim.bin`으로 되돌린다.
- 부인과·산과 정리본은 빌드 명령이 다르다. `shared/NEXT_SESSION_PROMPT.md`의 “부인과·산과 정리본 빌드”를 본다. 시험이 끝나 지금은 손대지 않는다.

## 4. 작업 종류별 바로가기
| 요청 | 할 일 |
|---|---|
| “○○ 기출해설 수정N” 공지(학번·문항·답) | 과목 HTML에서 그 `.quiz-card`의 정답과 해설을 고친다. 정답이 바뀌면 그 과목 정리본도 재빌드한다(`core_rebuild.py`). 정리본에 그 문항의 요점이 있으면 `kmed-private/core_exam_key_<책>.txt`도 고친다. |
| RC야마·야마 PDF 반영 | `.claude/skills/rc-yama-merge/SKILL.md` 절차를 따른다. 자동 유사도 배치는 금지다. 내용을 이해하고 칸 안에 녹여 쓴다. 충돌하면 야마를 따른다. |
| 정리본 설명·OX 고치기 | `kmed-private/core_notes_*`, `core_ox_*.txt`를 고친 뒤 `core_rebuild.py`를 돌린다. |
| 정리본 ♥ 기출 요점(단서·답·구별) 고치기 | `kmed-private/core_exam_key_<책>.txt`를 고친다(형식은 아래 5절). 그다음 `core_rebuild.py <책>`. |
| 화면 확인 | 공개 책은 라이브 URL `core_obgyn.html?b=<책>`에서 데스크톱과 모바일(390px)을 본다. 심계는 `core_rebuild.py sim --keep <폴더>`로 만든 `<폴더>/sim_plain.html`(레포 밖)로 본다. 실제 비밀번호를 브라우저에 넣지 않는다. |

## 5. 정리본 ♥ 기출 요점 파일 (2026-12-15 완성)
`kmed-private/core_exam_key_<gan|sim|chuna|soa|shin>.txt`. 한 줄에 하나씩 쓴다.
```
qid[ 같은문제qid …] | 긴 지문의 결정적 단서(짧은 문제는 빈칸) | 헷갈리는 보기와 가르는 점
#소단원id | ⚖️ 감별 | ⚠️ 함정            (빈칸 = 기존 유지, - = 삭제, " // " = 줄 나눔)
+qid n | 보기 n번 설명                    (간계 22학번처럼 보기를 전부 펼치는 문항용)
// 주석
```
- `**굵게**`를 쓸 수 있다. 내용 안에 `|`를 쓰지 않는다.
- 첫 qid가 대표 문항이다. **답이 다른 문제는 묶지 않는다.** O/X 문항과 객관식 문항도 묶지 않는다.
- 없는 qid를 쓰거나 같은 qid를 두 번 쓰면 빌드가 멈춘다. 새 문항에 요점이 없으면 해설 첫 문장이 대신 나온다.
- 빌드 로그의 `+ A ← B: …`는 B의 다른 정답 문장을 A에 합쳤다는 뜻이다. 엉뚱한 문장이 붙으면 둘을 따로 쓴다.
- 요점은 **정리본 본문과 대조해** 사실을 확인하고 쓴다. 틀린 사실을 지어내지 않는다.
  - 확인할 평문은 `core_rebuild.py --keep`으로 만든 `<책>_plain.html`에 있다.
- 보기를 전부 펼치는 학번은 `tools/core_exam.py`의 `FULL`이다(지금 간계 22학번).

## 6. 끝낼 때
- `STATE.md` 이력 1줄을 쓴다. 새 규칙이 생겼으면 `shared/DECISIONS.md`에 1행을 쓰고, 진행 중 작업은 `shared/NEXT_SESSION_PROMPT.md` “진행 상황”에 적는다.
- 사용자에게 한국어로 짧게 보고한다. 무엇이 바뀌었는지, 확인하지 못한 것은 무엇인지 적는다.
