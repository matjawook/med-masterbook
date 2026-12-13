# -*- coding: utf-8 -*-
# ENT RC yama: blend NEW points into ch1-ch5 (exact raw replacements, each must match once)
import sys
P='안이비인후과학_기말핵심_기출마스터북.html'
h=lambda n:'<span class="rc-h">'+'♥'*n+'</span>'
R=[
('급성(전정억제제 diazepam·수액)','급성(전정억제제 diazepam·'+h(1)+'오심·구토 억제제·수액)'),
('수 시간~수 일 지속 후 체위성으로 이행, ','수 시간~수 일 지속 후 체위성으로 이행('+h(1)+'오심·구토 동반 가능), '),
('<strong><span class="rc-h">♥♥</span>머리 위치 변화</strong>, 주로','<strong><span class="rc-h">♥♥</span>머리 위치 변화</strong>로 유발되는 '+h(2)+'<strong>말초성 전정계 질환</strong>, 주로'),
('여&gt;남, 50세 이상</td>','여&gt;남, 50세 이상, '+h(2)+'특발성(원인 불명)이 더 많음(두부외상·전정신경염·메니에르병·귀 수술·장기 비활동 관련)</td>'),
('70% 양측성). ','70% 양측성, '+h(1)+'이명 약 75%·어지럼 약 25%). '),
('감각신경성 난청+이명+현훈+안진 동반).','감각신경성 난청+이명+현훈+안진 동반, '+h(1)+'오심구토). 급성 중이염이 원인이면 '+h(1)+'<strong>고막절개술</strong>로 배농 + 항생제.'),
('<strong>장액성</strong>(<span class="rc-h">♥</span>세균 직접 침입 없이 독성 반응, ','<strong>장액성</strong>(<span class="rc-h">♥</span>세균 직접 침입 없이 독성 반응, '+h(1)+'급성 화농성 중이염의 흔한 합병증, 외림프액 호산구 침전물·내림프수종 가능, '),
('동측 안면마비·심한 이통·이개/외이도 수포). ','동측 안면마비·심한 이통·이개/외이도 수포) + '+h(2)+'<strong>감각신경성 난청·이명/현훈</strong>. '),
('<span class="rc-h">♥</span>타액/미각검사=고색신경.','<span class="rc-h">♥</span>타액/미각검사=고색신경, '+h(1)+'<strong>ENoG(신경전도검사)</strong> = 비침습적으로 말초신경 전도성·통합성 평가(요즘 많이 시행).'),
('<strong>House-Brackmann 척도 ★</strong>','<strong>House-Brackmann 척도 ★</strong> — '+h(1)+'안면 전체 마비 정도의 총체적 평가법(가장 널리 사용), 회복 시 Ⅰ·Ⅱ 만족 / Ⅲ·Ⅳ 불만족'),
('경유돌공(순수 말초 안면운동마비만!).','경유돌공(순수 말초 안면운동마비만! 예: Bell\'s palsy·다발성 신경염).'),
('<tr><th class="sub-k">예후</th>','<tr><th class="sub-k">증상 빈도</th><td class="sub-v">'+h(1)+'설인·삼차신경 감각감퇴·이상감각 80% · 바이러스 전구증 60% · 안면·경부 이상감각/동통 60% · 미각장애 57% · 청각과민 30% · 눈물감소 17%</td></tr><tr><th class="sub-k">진단기준</th><td class="sub-v">'+h(1)+'다른 질환 배제 진단: ① 편측 모든 안면근 불완전/완전 마비 ② 갑자기 발생 ③ 중추신경계·이과·소뇌교각 질환 등 배제</td></tr><tr><th class="sub-k">외상성 마비</th><td class="sub-v">'+h(1)+'벨마비 다음으로 흔함 — 의인성(중이·이하선·청신경종 수술 후) vs 비의인성(대부분 사고)</td></tr><tr><th class="sub-k">예후</th>'),
# ch2
('<tr><td><strong>비중격 · 비판막(nasal valve) ★</strong></td><td>','<tr><td><strong>비중격 · 비판막(nasal valve) ★</strong></td><td>'+h(2)+'<strong>비중격</strong> = 고정부(골판)+가동부(연골)로 된 중간판, 표면은 점막. '),
('Kiesselbach\'s plexus (Little\'s area)</strong>(코피 최다 발병).','Kiesselbach\'s plexus (Little\'s area)</strong>(코피 최다 발병) — '+h(2)+'전사골동맥·후사골동맥·접형구개동맥·상구순동맥·대구개동맥이 모임.'),
('</strong>, 7세까지 완만→<span class="rc-h">♥</span>사춘기','</strong>, 출생 시 '+h(1)+'매우 작거나 미발달→7세까지 완만→<span class="rc-h">♥</span>사춘기'),
('<strong>단독 접형동염 시 두통·시력변화 등 비특이 증상 주의</strong>.','<strong>단독 접형동염 시 두통·시력변화 등 비특이 증상 주의</strong>, '+h(1)+'얇은 골벽을 통해 두개·안와 내로 병변 파급.'),
('<tr><td colspan="2">농성+충혈(脾胃濕熱)</td></tr>','<tr><td colspan="2">농성+충혈(脾胃濕熱) — '+h(1)+'문진상 비색은 심하지 않고 진한 콧물 다량·머리가 묵직·피로·식욕부진·흉완비만 = 비위습열 (한랭에 반복되는 비색·끈적한 흰 콧물·오랜 병정 = 폐기허한)</td></tr>'),
('<strong>Lateral view</strong>(측면 → 전두동·접형동 깊이).','<strong>Lateral view</strong>(측면 → 전두동·접형동 깊이, '+h(1)+'겹쳐 보여 확진 어렵고 좌우 구분 불가 → CT가 가장 좋음).'),
# ch3
('<tr><td><strong>① 肺經溫熱·邪毒侵襲(폐경온열·사독침습)</strong></td>','<tr><td colspan="3"><strong>외비 외상(비골골절·비중격혈종) 내치</strong> — '+h(1)+'<strong>桃紅四物湯(도홍사물탕)</strong>을 거의 기본으로 사용(국소 청자·어종통·출혈·비골골절·비출혈·비중격혈종 모두), 香附子(향부자)·玄胡索(현호색)·乳香(유향)·沒藥(몰약)·仙鶴草(선학초)·梔子炭(치자탄) 가감</td></tr><tr><td colspan="3"><strong>'+h(1)+'外鼻腫瘍(외비종양) = 鼻疽(비저)</strong> — 종기와 비슷, 초기 '+h(1)+'鼻柱(비주)·鼻梁骨(비량골)이 자색, 발열·동통·종대 → 진행 시 '+h(1)+'단단히 붓고 둔통</td></tr><tr><td colspan="3"><strong>'+h(2)+'비전정피부염</strong> — '+h(2)+'코를 많이 풀거나 다른 원인으로 코 주위 피부가 허는 증상</td></tr><tr><td><strong>① 肺經溫熱·邪毒侵襲(폐경온열·사독침습)</strong></td>'),
('·<span class="rc-h">♥</span>肺風瘡(폐풍창)·赤鼻(적비))</th>','·<span class="rc-h">♥</span>肺風瘡(폐풍창)·赤鼻(적비)·糟鼻子(조비자)·鼻齄(비사))<br/>'+h(1)+'코 중심 뺨·턱·이마의 안면홍조·모세혈관확장·구진·농포</th>'),
('<span class="rc-h">♥</span>악취 없음!','<span class="rc-h">♥</span>악취 없음! 증상도 경하고 가피는 전방부에만'),
('루푸스·매독(楊梅瘡(양매창))·나병</strong>','루푸스·매독(楊梅瘡(양매창))·나병·'+h(2)+'건성 전비염(건조로 염증 호발)</strong>'),
('<td>협부·윗어금니 치통','<td>'+h(1)+'협부(상악동 부위)·윗어금니 치통'),
# ch4
('비내용종(鼻息肉·<span class="rc-h">♥♥♥♥♥</span>鼻痔(비치))</strong></td><td>','비내용종(鼻息肉(비식육)·'+h(1)+'鼻瘜肉(비식육)·<span class="rc-h">♥♥♥♥♥</span>鼻痔(비치))</strong></td><td>'+h(1)+'비폐색(중비도를 막음)·후각장애·비루·두통·유루, 초기 반투명 맑은 석류 모양 → 커지며 담홍·암홍·회백색. '),
('<tr><td><strong>국소원인 ★</strong></td>','<tr><td colspan="2"><strong>'+h(2)+'鼻出血(비출혈)</strong> — 코피(보통 비염 동반)</td></tr><tr><td><strong>국소원인 ★</strong></td>'),
('<tr><td><strong><span class="rc-h">♥♥♥</span>병태생리</strong></td>','<tr><td colspan="2"><strong>'+h(3)+'알레르기 비염</strong> ('+h(3)+'鼻噴(비분) · '+h(2)+'鼻鼽(비구)·鼻嚔(비체)·鼻痒(비양)·鼽水(구수)·鼻涕(비체) 범주) — '+h(2)+'겨울 냉기가 허함을 더하면 재채기, '+h(2)+'맑은 콧물·가려움·재채기</td></tr><tr><td><strong><span class="rc-h">♥♥♥</span>병태생리</strong></td>'),
('<th style="width:24%;"><span class="rc-h">♥</span> 급성 비염</th>','<th style="width:24%;"><span class="rc-h">♥♥♥</span> 급성 비염 ('+h(2)+'鼻鼽(비구))</th>'),
('<td class="sub-v">건조·발적, 부종 없음, 1~3일</td>','<td class="sub-v">건조·발적, 부종 없음, 1~3일 · 신위화감·'+h(1)+'미열과 오한·근육통, '+h(2)+'재채기, '+h(1)+'인두이물감(소양감)</td>'),
('<td class="sub-v">수양성 비루·부종</td>','<td class="sub-v">수양성 비루·부종 · '+h(2)+'콧물·코막힘·후각저하</td>'),
# ch5
('심하면 안비(saddle nose).</td></tr><tr><td><strong>빈코증후군','심하면 안비(saddle nose). '+h(1)+'주로 사춘기 이후 비폐색과 함께, 두통·후각장애(심하면 소실).</td></tr><tr><td><strong>빈코증후군'),
('<td class="sub-v">권태감(최다) · <span class="rc-h">♥</span>미열','<td class="sub-v">권태감(최다) · '+h(1)+'두통 · <span class="rc-h">♥</span>미열'),
('<span class="rc-h">♥</span>황색 탁체 · 농 배설 전','<span class="rc-h">♥</span>황색 탁체 다량 · '+h(3)+'비색이 비교적 심함 · 농 배설 전'),
('<strong>악성 10~13%</strong>] vs 버섯/폴립상[비중격·5%])','<strong>악성 10~13%</strong>] vs 버섯/폴립상[비중격·5%], '+h(1)+'주변 골조직 파급성이 강해 완전 절제 원칙)'),
('사춘기 후 정지).</td></tr>','사춘기 후 정지, 발생부위에 따라 범발성/국소성).</td></tr>'),
('<td class="sub-v">대부분 <strong><span class="rc-h">♥</span> 상악동</strong> <span class="rc-h">♥♥♥</span>(초기 무증상 다수)</td></tr>','<td class="sub-v">대부분 <strong><span class="rc-h">♥</span> 상악동</strong> <span class="rc-h">♥♥♥</span>(초기 무증상 다수)</td></tr><tr><th class="sub-k">증상 순서</th><td class="sub-v">'+h(1)+'초기 무증상 혹은 비폐색 → 동통 → 화농성 비루 / 진행 시 '+h(4)+'동통·비폐색·암자색 출혈·악취·협부종창</td></tr>'),
]
s=open(P,encoding='utf-8').read(); bad=0
for a,b in R:
    c=s.count(a)
    if c!=1: print('FAIL',c,a[:60]); bad+=1; continue
    s=s.replace(a,b)
print('edits',len(R),'fails',bad)
if not bad and '--apply' in sys.argv: open(P,'w',encoding='utf-8').write(s); print('applied')
