"""Fix bu 07-1 formula index labels (2026-12-13)."""
import sys
P = '부인과_기말핵심_기출마스터북.html'
POP = ' <span class="rx-dis">— 陰挺(음정: 자궁탈출증)</span>'
R = [
 ('<a href="#card-w10-eumchang">肝經濕熱型(간경습열형)</a> <span class="rx-dis">— 과민성방광</span>',
  '<a href="#card-w10-eumchang">肝經濕熱型(간경습열형)</a> <span class="rx-dis">— 陰瘡(음창)</span>'),
 ('<li><a href="#card-w10-eumchang">熱毒陰瘡(열독음창)</a></li>', '<li><a href="#card-w10-eumchang">熱毒陰瘡(열독음창)</a> <span class="rx-dis">— 陰瘡(음창)</span></li>'),
 ('<li><a href="#card-w12-jingjia">血瘀型(혈어형)</a></li>', '<li><a href="#card-w12-jingjia">血瘀型(혈어형)</a> <span class="rx-dis">— 癥瘕(징가)</span></li>'),
 ('<li><a href="#card-w14-pop">氣虛下陷型(기허하함형)</a></li>', '<li><a href="#card-w14-pop">氣虛下陷型(기허하함형)</a>' + POP + '</li>'),
 ('<li><a href="#card-w14-pop">腎虛不固型(신허불고형)</a></li>',
  '<li><a href="#card-w14-pop">腎虛不固型(신허불고형)</a> <span class="rx-dis">— 陰挺(음정: 자궁탈출증) (擧元煎(거원전) 合(합) 八味地黃丸(팔미지황환))</span></li>'
  '<li><a href="#card-w12-myoma">氣虛血瘀型(기허혈어형)</a> <span class="rx-dis">— 자궁근종 월경기 (擧元煎(거원전) 加味(가미))</span></li>'),
]
R2 = [
 ('<a href="#card-w14-oab-ui">脾肺氣虛型(비폐기허형)</a> <span class="rx-dis">— 과민성방광</span>',
  '<a href="#card-w14-oab-ui">脾肺氣虛型(비폐기허형)</a> <span class="rx-dis">— 요실금 (과민성방광은 保元湯(보원탕)·蔘芪湯(삼기탕))</span>'),
 ('<a href="#card-w14-oab-ui">氣虛不固型(기허불고형)</a> <span class="rx-dis">— 과민성방광</span>',
  '<a href="#card-w14-oab-ui">氣虛不固型(기허불고형)</a> <span class="rx-dis">— 만성 방광염</span>'),
]
if '--r2' in sys.argv: R = R2
t = open(P, encoding='utf-8').read()
i = t.index('id="sec-rxindex"'); j = t.index('</section>', i)
s = t[i:j]
for o, n in R:
    assert s.count(o) == 1, (s.count(o), o[:70]); s = s.replace(o, n)
o = '<li><a href="#card-w14-pop">濕熱下注型(습열하주형)</a></li>'
assert '--r2' in sys.argv or s.count(o) == 2; s = s.replace(o, '<li><a href="#card-w14-pop">濕熱下注型(습열하주형)</a>' + POP + '</li>')
s = s.replace('(본문 표·기출 해설에서 자동 취합)', '병증명은 실제로 그 처방이 나오는 질환 기준입니다.')
t = t[:i] + s + t[j:]
if '--apply' in sys.argv:
    open(P, 'w', encoding='utf-8', newline='').write(t); print('written')
