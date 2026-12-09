# TASK_20261209_PRIVATE_SIM - 심계 요약본 개인 전용 추가

- 입력: 카카오톡 받은 파일 `9-14 요악본.pdf` (27p)
- 결과: `private/sim_additions.json` (29개 박스, 보충 76항목, 말야마 213줄) - 로컬 전용, gitignore
- 공개 변경: 심계 HTML에 `pv-loader`(데이터 없는 일반 로더)와 `.gitignore`의 `private/`
- 사용: 심계 페이지 URL 뒤 `#pv-import` -> JSON 파일 선택 -> 해당 브라우저에만 저장 (끄기/삭제 버튼 제공)
- 주의: 브라우저 데이터 삭제 시 사라짐(재가져오기), 기기마다 1회 가져오기 필요
