# 다음 작업자 이어받기 프롬프트 (Gemini·Claude 공용, 복사해서 첫 메시지로 붙여넣기)

```
kmed-masterbook 레포(C:\Users\wongu\Documents\kmed-masterbook) 이어서 작업해줘.
시작 전 GEMINI.md → HANDOFF.md → STATE.md(최근 변경 이력 상단 10줄) → shared/DECISIONS.md → shared/NEXT_SESSION_PROMPT.md "진행 상황" 순서로 읽어.
지금 진행 중인 작업은 없다(2026-12-15 기준). 내가 다음에 보내는 요청을 GEMINI.md 4절·4-1절대로 처리해.
주로 할 일: 내가 과목별 야마·기출 시험지·기출해설지를 보내면 그 과목 HTML에서
 ① 누락 내용 보충(맞는 표 칸에 녹여 쓰고 ♥) ② ♥ 표시 바로잡기(실제 기출 포인트에만) ③ 기출 정답·해설을 해설지에 맞게 업데이트
 ④ 각 문항을 내용이 맞는 소챕터 바로 밑으로 배치하고, 그 위 "🔎 기출분석"(🎯핵심·⚖️감별·⚠️함정) 카드를 예전 형식 그대로 작성·갱신
 ⑤ 표 가독성·줄바꿈 정리(긴 줄글 분할, 3개 이상 나열은 sub-tbl, 모바일 390px에서 넘침 없음). **가독성이 제일 중요.**
(기본: Antigravity·Gemini CLI에서 레포 폴더를 열고 파일을 직접 고쳐 push. 웹 채팅은 HTML 전체 출력이 잘리므로 아래는 짧은 파일에만. Gemini 웹·AI Studio라 레포에 직접 못 쓰면: 내가 올린 gemini_edit 경량 HTML을 고쳐 HTML 전체를 kmed_masterbook_<과목>_<내용>.zip 으로 줘.
 첫 줄 <!-- kmed-base … --> 표식과 __GEMINI_IMG_NNN__ 표시는 지우지 말고 </html>까지 끝까지. 정리본 요점을 바꿨으면 core_exam_key_<책>.txt도 같이.
 내 PC의 자동배포 감시기가 현재 파일 위에 합쳐서 검증·배포한다. GEMINI.md 3-1절.)

지킬 것:
- 비밀번호(kmed-private/말야마_비밀번호.txt) 내용은 절대 출력·커밋 금지. tools/core_rebuild.py가 알아서 읽는다. kmed-private 폴더는 커밋 금지.
- 수정 → (정리본에 영향 있으면) python -X utf8 tools/core_rebuild.py <책|all> → python -X utf8 gemini_sync.py pack <과목> → python -X utf8 verify.py 22 PASS / 0 WARN / 0 FAIL → STATE.md "## 3. 최근 변경 이력" 맨 위 1줄 → 바꾼 파일만 git add(git add -A 금지, .agents/state/*·private/·gemini_edit/·auto_deploy.py·자동배포_켜기.bat 제외) → 영어 커밋(끝에 "Generated with oh-my-agent" 빈줄 "Co-Authored-By: First Fluke <our.first.fluke@gmail.com>") → git push origin main → python -X utf8 tools/live_check.py <push한 파일들> 로 LIVE 확인. 중간에 "배포할까요?" 묻지 말고 끝까지.
- 심계를 안 고쳤으면 재빌드 뒤 git checkout -- pv/core_sim.bin pv/sum_sim.bin (암호화라 매번 바이트만 바뀜).
- 기출 지문·보기 원문 유지, 한자 뒤 한글 독음, 새 내용은 표 칸에 녹여 쓰기, STORE_KEY·문항 id·소단원 id 불변.
- 2~3MB HTML은 통째로 읽거나 출력하지 말고 Python으로 필요한 부분만. 사실은 본문·해설과 대조하고 지어내지 마.
- 응답은 한국어로 짧게. 끝나면 바뀐 것과 확인 못 한 것을 보고.
```

## 부인과·산과 정리본 빌드 (참고, 시험이 끝나 지금은 손대지 않음)
산과를 고쳤으면 먼저 `python -X utf8 tools/san_rxsummary.py`.
암호화 카드 재빌드(비밀번호는 절대 출력 금지, kmed-private 커밋 금지):
   export KMED_PV_PW="$(tr -d '\r\n' < ../kmed-private/말야마_비밀번호.txt)"
   python -X utf8 tools/sum_build.py 산과_기말핵심_기출마스터북.html san --budget 12520 --rx --mly ../kmed-private/pv_san.json --dump <scratch>/san_rx.html
   python -X utf8 tools/sum_build.py 부인과_기말핵심_기출마스터북.html bu --dump <scratch>/bu_sum.html
   (합본 정리본은 위 dump가 아니라 아래 --core dump로 만든다. --core는 pv/에 쓰지 않는다)
   python -X utf8 tools/sum_build.py 부인과_기말핵심_기출마스터북.html bu --core ../kmed-private/core_notes_bu.json --dump <scratch>/bu_core.html
   python -X utf8 tools/sum_build.py 산과_기말핵심_기출마스터북.html san --budget 12520 --rx --mly ../kmed-private/pv_san.json --core ../kmed-private/core_notes_san.json --dump <scratch>/san_core.html
   python -X utf8 tools/core_build.py obgyn <scratch>/bu_core.html <scratch>/san_core.html
   (간계·추나·심계·소아·신계 정리본 = core_build.py gan|chuna|sim|soa|shin, 명령은 ../kmed-private/README_인수인계.md 맨 끝. 이 다섯 과목의 pv/sum_*.bin은 버튼이므로 sum_build 기본 출력으로 덮어쓰지 않는다)
   unset KMED_PV_PW
개수 불변 확인: 산과 class="qo 615, quiz-card 212, <img 20

## 진행 상황 (작업자가 계속 갱신)
- 2026-12-13 Claude(계정1): 산과 아침통 감별표 세분 배포(5a8a61f). 오개념 점검 시작.
- 2026-12-13 Claude(계정1): 산과 오개념 점검 완료·배포 (specs: 산과_misconception_fix.py, _fix2.py, 산과_rxindex_fix.py). **남은 것: 부인과 전체 점검** (본문 표+기출 해설; 부인과에도 탕별 색인이 있으면 질환명 오표기 확인 — 산과는 카드 제목 첫 질환명으로 잘못 붙어 있었음). 부인과 수정 후 sum_build bu + core_build 재빌드 필수.
- 2026-12-13 Claude(계정1): 부인과 탕별 색인 수정 + 10주차(1-1~1-5) 점검 완료·배포 (specs: 부인과_rxindex_fix.py, 부인과_misconception_fix.py --b 0/1). **남은 것: 부인과 2-2(매독 표 이후)~5-5 점검.** 부인과 sum 빌드는 `--rx`/`--mly` 없이: `sum_build.py 부인과_기말핵심_기출마스터북.html bu --dump <scratch>/bu_sum.html`.
- 2026-12-13 Claude(계정1): 부인과 11~14주차(2-2~5-5) + 06 변증→처방 표 점검 완료·배포 (부인과_misconception_fix.py --b 2). **산과·부인과 오개념 점검 전체 완료.** 남겨 둔 보류 항목(근거 불충분, 야마 원문 확인 시에만 수정): 산과 加蔘生化湯(가삼생화탕) 黑薑(흑강) "보기지혈" 문구·산욕열 38.0/38.3℃·풍한침습 舌紅(설홍); 부인과 寒凝陰瘡(한응음창) 苔薄黃(태박황)·항문거근 U자 근육 구성(치골직장근 vs 치골항문근)·방광염 만성 肝腎陰虛(간신음허)=濟生腎氣丸(제생신기환)·HIFU 적응 문구.
- 2026-12-13 Claude: 위 보류 항목을 RC야마 PDF(`C:\Users\wongu\Downloads`)와 전부 대조해 종결(산부_held_items_fix.py). **남은 항목 없음.** 이후 산과 sum 빌드는 `--budget 12520`를 붙여야 기존 ♥ 행이 빠지지 않는다.
- 2026-12-13 Claude: 합본 정리본(core_obgyn) 이해도 개선 완료·배포. 설명 원문은 `../kmed-private/core_notes_bu.json`·`core_notes_san.json`에서 고치고 위 2번 명령으로 재빌드한다. **남은 항목 없음.**
- 2026-12-13 Claude: 합본 정리본에 OX 272문항 추가·배포. 문항은 `../kmed-private/core_ox_bu.txt`·`core_ox_san.txt`에서 고치고 2번 명령(core_build)으로 재빌드한다. 소단원 id와 OX 묶음이 다르면 빌드가 멈춘다.
- 2026-12-15 Claude: 핵심 정리본 5권 ♥ 기출을 "단서 → 답 → 구별"로 전면 재작성·배포(f1bf650). 요점 원고 `kmed-private/core_exam_key_<책>.txt`. 한 번에 재빌드하는 `tools/core_rebuild.py`, 배포 확인 `tools/live_check.py`, Gemini용 `GEMINI.md` 추가. **남은 항목 없음.** 확인 못 한 것: 심계 정리본은 잠금이라 실제 페이지 대신 평문 덤프로만 확인.
