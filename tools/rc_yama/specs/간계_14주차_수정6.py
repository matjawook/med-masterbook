"""간계 14주차 — RC야마 수정6 공지 반영 (호중구감소증·골수섬유증·자반증·ITP·혈관계·섬유소용해)."""
S = 'sec-ch7'
EDITS = [
 dict(sec=S, a='ANC = 백혈구 수(WBC) × 호중구 비율', op='app',
      new='<br/>말초혈액 검사에서 호중구가 <strong>1,500/mm³ 이하</strong>이면 호중구감소증으로 본다.'),
 dict(sec=S, a='고열, 오한, 구창 등 감염이 한창 심할 때', op='rep', old='고열, 오한, 구창 등 감염이 한창 심할 때',
      new='고열, 오한, 구창, <strong>인통</strong> 혹은 <strong>구강·인후의 궤양</strong>, 두통 등 감염이 한창 심할 때'),
 dict(sec=S, a='빈혈·감염 + 골수외 조혈로', op='rep', old='골수외 조혈로 <strong>간비종대</strong>',
      new='비장·세망내피계 등 <strong>골수 외 조직에서 조혈</strong>이 일어나 <strong>간비종대</strong>'),
 dict(sec=S, a='알레르기성 자반증(HSP) · 혈소판 기능장애', op='rep', old='혈소판 기능장애', new='혈소판의 <strong>질적 기능장애</strong>'),
 dict(sec=S, a='아스피린 · 항히스타민제 · 항생제 · 알코올 · 스테로이드 · 요독증', op='set',
      new='<strong>약물</strong>: 아스피린 · 항히스타민제 · 항생제 · 알코올 · 덱스트란 · 스테로이드<br/><strong>질병</strong>: 요독증 · 백혈병 · 간질환 · 선천성심장병(청색증형)'),
 dict(sec=S, a='수주~3개월, ♥6개월 이내 자연관해', op='app',
      new='<br/><strong>80% 이상이 자연관해</strong>한다. 이 중 1/2은 1개월 이내에, 나머지는 4개월 이내에 낫는다.<br/>드물게 미열이 있다.'),
 dict(sec=S, a='출혈경향 개선이 목표', op='row',
      new='<tr><td><strong>치료 원칙 · 면역글로불린</strong></td><td class="has-sub-tbl" colspan="2">'
      + SUB(('치료 대상', '혈소판 수가 정상 이하라는 이유만으로 <strong>모든 환자를 치료하지는 않는다</strong>. 2만/μL 미만이면서 출혈이 있거나, 1만 미만이거나, 수와 무관하게 출혈이 심할 때 치료한다.'),
            ('IVIG (γ-글로불린 대량요법)', '부신피질호르몬보다 <strong>효과가 빠르고 오래 지속</strong>되지만 비용이 더 크다.'),
            ('Anti-D', 'IVIG와 기전이 비슷하고 <strong>투약 시간이 짧고 부작용이 적다</strong>.')) + '</td></tr>'),
 dict(sec=S, a='★ 영문명 객관식 선지 출제 예고!', op='app',
      new='<br/><strong>치료</strong>: 경과관찰 또는 전기소작술 · 레이저소작술 · 에스트로겐 · 비중격피부성형술 · 색전술'),
 dict(sec=S, a='순환 응고 억제제(인자 간 반응', op='rep', old='심한 간질환·백혈병 합병증, Plasmin',
      new='심한 간질환의 합병증. <strong>외과적 수술 후 폐수종 같은 합병증, 악성종양, 백혈병</strong>에서도 발견. Plasmin'),
]
