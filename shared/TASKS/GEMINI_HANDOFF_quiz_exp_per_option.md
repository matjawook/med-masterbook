# TASK: GEMINI_HANDOFF_quiz_exp_per_option
Status: TODO
Owner: Gemini (handed over from Claude Code, 2026-12-11)

## 현재 상태
- origin/main 최신 = `d39f895` (방사선 최종 정리). 로컬 worktree는 origin/main과 동일, 미푸시 작업 없음.
- 푸시 거부(non-fast-forward) 발생 시: 로컬 `med-masterbook` 폴더에서
  ```
  git pull --rebase --autostash
  git push origin HEAD:main
  ```
- 작업 전 `STATE.md` → `shared/DECISIONS.md` → `CLAUDE.md` 읽기. 커밋 메시지는 영어, `git add -A` 금지 (`.agents/state`, `private/`, `auto_deploy.py`, `자동배포_켜기.bat` 제외).

## 남은 요청 (사용자 마지막 지시, 미착수)
"정답선지에만 해설이 있고 그 안에 ①~⑤ 근거가 다 들어있는 경우가 있음 → ①~⑤를 각 선지 행에 알맞게 나눠 넣을 것."
- 대상: 기출 해설 표(`.quiz-card` 내 해설 `<table>`, `tools/quiz_exp_table.py`로 만든 선지|판정|해설·근거 구조). 정답 행 한 칸에 ①~⑤가 몰려 있고 오답 행 칸이 비었거나 중복인 경우.
- 방사선은 `①~⑤` 3개 이상이 든 긴 행을 찾는 스크립트로 0건 → 방사선은 아님. **다른 17과목 전체 스캔 필요** (특히 정답 행 해설에 ①②③④⑤ 3개 이상 + 다른 행 빈 칸).
- 처리: 정답 행 문장에서 선지별 근거를 분리해 각 선지 행으로 이동, 정답 행엔 자기 근거만 남김. 내용 임의 창작 금지(원문 해설 범위 내).
- 완료 후: `python -X utf8 verify.py` 19/19 PASS, WARN/FAIL 0 → STATE.md 최근 변경 이력 1줄 → 영어 커밋 → push.

## 지켜야 할 규칙 요약
- STORE_KEY / `LS_PFX` 변경 금지, 한자는 `漢字(한자)` 병기(퀴즈 지문·보기 제외), 외부 이미지 금지, ♥는 `<span class="rc-h">`.
- 추가 내용은 별도 박스 없이 해당 표 칸에 녹여 쓰기, 3개 이상 나열은 `sub-tbl`.
- 도구: `tools/rc_yama/` (apply_spec.py, hearts_apply.py), `gemini_sync.py pack/unpack`.
