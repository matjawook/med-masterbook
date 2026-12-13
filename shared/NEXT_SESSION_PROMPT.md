# 다음 Claude 계정 이어받기 프롬프트 (복사해서 첫 메시지로 붙여넣기)

```
kmed-masterbook 레포(C:\Users\wongu\Documents\kmed-masterbook) 이어서 작업해줘.
시작 전 CLAUDE.md → STATE.md(최근 변경 이력 상단) → shared/DECISIONS.md → shared/NEXT_SESSION_PROMPT.md 순서로 읽어.

[진행 중 작업] 산과·부인과 HTML 오개념 점검
- 요청 원문: "부인과나 산과 읽어보고 오개념 생길수 있거나 그런 조심스러운 부분 체크해서 내용이나 표 수정 해줘"
- 방법: 본문 표 + 기출 해설(정답·상세 해설·선지 해설)을 읽고, ① 본문 표와 해설끼리 서로 다른 말(출전·예후·수치·독음) ② 헷갈리게 쓴 문장(예: "기출 주의: 일부 족보에서…" 같은 반대 정보) ③ 잘못된 독음(數=삭) 을 찾아 고친다. 기출 지문·보기(.quiz-stem/.quiz-opt)는 원문 유지.
- 아래 "진행 상황"에 끝난 범위·남은 범위가 적혀 있다. 남은 범위부터 이어서 한다.
- 수정은 tools/rc_yama/specs/ 에 (old,new) 치환 스펙 파이썬으로 작성(각 old 1회 등장 assert, open(...,newline='') 로 저장 — CRLF 금지).

[수정 후 공통 파이프라인]
1. 산과를 고쳤으면: python -X utf8 tools/san_rxsummary.py (공개 처방정리 재생성)
2. 암호화 카드 재빌드(비밀번호는 절대 출력 금지, kmed-private 커밋 금지):
   export KMED_PV_PW="$(tr -d '\r\n' < ../kmed-private/말야마_비밀번호.txt)"
   python -X utf8 tools/sum_build.py 산과_기말핵심_기출마스터북.html san --budget 12520 --rx --mly ../kmed-private/pv_san.json --dump <scratch>/san_rx.html
   python -X utf8 tools/sum_build.py 부인과_기말핵심_기출마스터북.html bu --dump <scratch>/bu_sum.html
   (합본 정리본은 위 dump가 아니라 아래 --core dump로 만든다. --core는 pv/에 쓰지 않는다)
   python -X utf8 tools/sum_build.py 부인과_기말핵심_기출마스터북.html bu --core ../kmed-private/core_notes_bu.json --dump <scratch>/bu_core.html
   python -X utf8 tools/sum_build.py 산과_기말핵심_기출마스터북.html san --budget 12520 --rx --mly ../kmed-private/pv_san.json --core ../kmed-private/core_notes_san.json --dump <scratch>/san_core.html
   python -X utf8 tools/core_build.py obgyn <scratch>/bu_core.html <scratch>/san_core.html
   (간계·추나·심계·소아·신계 정리본 = core_build.py gan|chuna|sim|soa|shin, 명령은 ../kmed-private/README_인수인계.md 맨 끝. 이 다섯 과목의 pv/sum_*.bin은 버튼이므로 sum_build 기본 출력으로 덮어쓰지 않는다)
   unset KMED_PV_PW
3. python -X utf8 verify.py → 22 PASS / 0 WARN / 0 FAIL 필수
4. 개수 불변 확인: 산과 class="qo 615, quiz-card 212, <img 20
5. STATE.md "## 3. 최근 변경 이력" 맨 위 1줄 추가
6. git add 는 바꾼 파일만 (절대 git add -A 금지, .agents/state/*, private/, auto_deploy.py, 자동배포_켜기.bat 제외)
7. 커밋 메시지 영어 + 끝에 "Generated with oh-my-agent" 빈줄 "Co-Authored-By: First Fluke <our.first.fluke@gmail.com>", push origin main
- Bash에서 프로젝트 경로에 grep/find 금지(훅 차단) → python str.find 사용. 대형 HTML에 복잡한 정규식 금지(멈춤).
- 응답은 한국어.
```

## 진행 상황 (작업자가 계속 갱신)
- 2026-12-13 Claude(계정1): 산과 아침통 감별표 세분 배포(5a8a61f). 오개념 점검 시작.
- 2026-12-13 Claude(계정1): 산과 오개념 점검 완료·배포 (specs: 산과_misconception_fix.py, _fix2.py, 산과_rxindex_fix.py). **남은 것: 부인과 전체 점검** (본문 표+기출 해설; 부인과에도 탕별 색인이 있으면 질환명 오표기 확인 — 산과는 카드 제목 첫 질환명으로 잘못 붙어 있었음). 부인과 수정 후 sum_build bu + core_build 재빌드 필수.
- 2026-12-13 Claude(계정1): 부인과 탕별 색인 수정 + 10주차(1-1~1-5) 점검 완료·배포 (specs: 부인과_rxindex_fix.py, 부인과_misconception_fix.py --b 0/1). **남은 것: 부인과 2-2(매독 표 이후)~5-5 점검.** 부인과 sum 빌드는 `--rx`/`--mly` 없이: `sum_build.py 부인과_기말핵심_기출마스터북.html bu --dump <scratch>/bu_sum.html`.
- 2026-12-13 Claude(계정1): 부인과 11~14주차(2-2~5-5) + 06 변증→처방 표 점검 완료·배포 (부인과_misconception_fix.py --b 2). **산과·부인과 오개념 점검 전체 완료.** 남겨 둔 보류 항목(근거 불충분, 야마 원문 확인 시에만 수정): 산과 加蔘生化湯(가삼생화탕) 黑薑(흑강) "보기지혈" 문구·산욕열 38.0/38.3℃·풍한침습 舌紅(설홍); 부인과 寒凝陰瘡(한응음창) 苔薄黃(태박황)·항문거근 U자 근육 구성(치골직장근 vs 치골항문근)·방광염 만성 肝腎陰虛(간신음허)=濟生腎氣丸(제생신기환)·HIFU 적응 문구.
- 2026-12-13 Claude: 위 보류 항목을 RC야마 PDF(`C:\Users\wongu\Downloads`)와 전부 대조해 종결(산부_held_items_fix.py). **남은 항목 없음.** 이후 산과 sum 빌드는 `--budget 12520`를 붙여야 기존 ♥ 행이 빠지지 않는다.
- 2026-12-13 Claude: 합본 정리본(core_obgyn) 이해도 개선 완료·배포. 설명 원문은 `../kmed-private/core_notes_bu.json`·`core_notes_san.json`에서 고치고 위 2번 명령으로 재빌드한다. **남은 항목 없음.**
- 2026-12-13 Claude: 합본 정리본에 OX 272문항 추가·배포. 문항은 `../kmed-private/core_ox_bu.txt`·`core_ox_san.txt`에서 고치고 2번 명령(core_build)으로 재빌드한다. 소단원 id와 OX 묶음이 다르면 빌드가 멈춘다.
