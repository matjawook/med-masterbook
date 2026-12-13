"""추나 21학번 3-2 중간 근막 11문항(31~40·49) 추가 + 본문 표에 내전근·비복근 반영. 인자: 사진 폴더."""
import sys, io, base64
from PIL import Image
F = '추나의학_기말핵심_기출마스터북.html'
h = open(F, encoding='utf8', newline='').read()
H = '<span class="rc-h">♥</span>'
N = '①②③④⑤'
JUMP = '<a class="exam-q-jump" href="#c6-myofascial">6-1. 근막추나 7대 이완강화기법 · 근육 단축평가 ↗</a>'

def sub(old, new):
    global h
    assert h.count(old) == 1, (h.count(old), old[:80])
    h = h.replace(old, new)

def pic(name):
    im = Image.open(f'{sys.argv[1]}/{name}').convert('RGB'); im.thumbnail((900, 900))
    b = io.BytesIO(); im.save(b, 'WEBP', quality=80)
    i = h.index('<span style="display:block;margin:8px 0;"><img alt="image18.png"'); j = h.index('src="data:', i); k = h.index('"', j + 5); e = h.index('</span>', k) + 7
    return '<br/>' + h[i:j].replace('image18.png', name.replace('chu_', '21중간 ')) + 'src="data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode() + h[k:e]

def head(q, no, typ):
    return (f'<div class="quiz-head">\n<div class="quiz-badges">\n<span class="exam-q-badge">21학번 3-2 중간 {no}번</span>\n'
            f'<span class="quiz-type-badge">{typ}</span>\n<span class="quiz-status-pill" id="status-{q}">미채점</span>\n</div>\n{JUMP}\n</div>\n')

def mcq(q, no, stem, opts, ans, page, why):
    b = ''.join(f'<button class="quiz-opt" data-idx="{i}" data-qid="{q}" type="button">{N[i]} {o}</button>' for i, o in enumerate(opts))
    rows = ''.join(f'<tr><td class="qo"><strong>{N[i]}</strong> {o}</td><td style="text-align:center;">{"<strong>O</strong>" if i == ans else "X"}</td><td>{w}</td></tr>'
                   for i, (o, w) in enumerate(zip(opts, why)))
    return (f'<div class="quiz-card" data-answer="{ans}" data-max="1" data-qid="{q}" data-type="mcq" id="quiz-{q}">\n' + head(q, no, '객관식')
            + f'<div class="quiz-stem">{stem}</div>\n<div class="quiz-options">{b}</div>\n<div class="quiz-actions">\n'
            f'<button class="quiz-btn primary btn-grade-one" data-qid="{q}" type="button">✅ 채점하기</button>\n'
            f'<button class="quiz-btn btn-exp-one" data-qid="{q}" type="button">📖 정답·해설</button>\n'
            f'<button class="quiz-btn btn-reset-one" data-qid="{q}" type="button">↺ 다시 풀기</button>\n</div>\n'
            f'<div class="quiz-feedback" data-exp="1" id="fb-{q}" style="display:none;"><p><strong>정답: {N[ans]}</strong> <span style="opacity:0.8;font-size:0.88em;">(RC야마 {page} · 해설지 기준)</span></p>'
            '<div class="table-wrap" style="margin-top:6px;"><table class="tbl exp-tbl"><thead><tr><th style="width:34%;">선지</th><th style="width:8%;">판정</th><th style="width:58%;">해설 · 근거</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div></div>\n</div>\n')

Q = [
 (31, '근육이 신장수용기로서 제 역할을 하지 못할 때 근육이 ( ) 되고, ( )에 압통점이 생긴다. 빈칸에 들어갈 말로 옳게 짝지어진 것은?',
  ['신장-근복', '신장-근기시점', '단축-근복', '단축-근종지점', '이완-근복'], 2, 'p.137',
  ['압통점 위치는 맞지만, 근육은 신장이 아니라 <strong>단축</strong>된다.', '근육은 <strong>단축</strong>되고 압통점은 기시점이 아니라 <strong>근복</strong>에 생긴다.',
   '근방추가 신장수용기 역할을 못 하면 근육이 <strong>단축</strong>되고 <strong>근복</strong>에 압통점이 생긴다. (RC야마 p.137)', '단축은 맞지만 압통점은 종지점이 아니라 <strong>근복</strong>에 생긴다.', '압통점 위치는 맞지만, 근육은 이완이 아니라 <strong>단축</strong>된다.']),
 (32, '이상근은 일정 각도 이상 굴곡하면 기능이 바뀌어서 내회전한다. 그 각도는?', ['30°', '40°', '50°', '60°', '70°'], 3, 'p.169',
  ['아직 원래대로 외회전근으로 작용하는 범위다.', '아직 원래대로 외회전근으로 작용하는 범위다.', '아직 원래대로 외회전근으로 작용하는 범위다.',
   '고관절을 <strong>60° 이상</strong> 굴곡하면 이상근이 고관절을 내회전시킨다. 그래서 이 기법은 60° 이하에서 한다. (RC야마 p.169)', '기준이 되는 각도는 70°가 아니라 60°다.']),
 (33, '대흉근의 이완강화기법을 시행할 때, 환자의 측팔 외전 각도로 옳은 것을 쇄골지, 흉골지, 복근지에 맞추어 고르시오.',
  ['45 / 90 / 135', '120 / 100 / 90', '90 / 45 / 135', '30 / 60 / 90', '135 / 90 / 45'], 0, 'p.156',
  ['쇄골지 <strong>45°</strong>, 흉골지 <strong>90°</strong>, 복근지 <strong>135°</strong>만큼 환측 팔을 외전한다. (RC야마 p.156)', '아래쪽 섬유로 갈수록 각도가 커져야 하는데 거꾸로 줄어든다.', '쇄골지와 흉골지 각도가 바뀌었다.', '흉골지 90°, 복근지 135°여야 한다.', '순서가 반대다.']),
 (34, '상부승모근 이완강화기법에서 보조수의 위치는?', ['쇄골 부착부', '승모근 근복', '오구돌기', '늑골', '주관절'], 0, 'p.146',
  ['보조수는 상부승모근이 끝나는 <strong>쇄골 부착부</strong>를 고정한다. (RC야마 p.146)', '근복은 압통점이 생기는 곳이다. 고정하는 곳이 아니다.', '오구돌기에는 상부승모근이 붙지 않는다.', '늑골은 대흉근 복근지에서 보조수가 고정하는 곳이다.', '주관절은 이 기법에서 접촉하지 않는다.']),
 (35, '장요근 근육의 이완/강화 기법에서 주동수의 위치는?', ['전상장골극', '슬개골상부', '전경골근', '슬와부', '족관절'], 1, 'p.163~164',
  ['전상장골극은 <strong>보조수(두방수)</strong>가 골반을 고정하는 곳이다. (RC야마 p.163)', '주동수는 <strong>슬개골 상부</strong>에 접촉한다. (RC야마 p.163~164)', '장요근 기법에서 접촉하지 않는다.', '장요근 기법에서 접촉하지 않는다.', '장요근 기법에서 접촉하지 않는다.']),
 (36, '다음은 어떤 근육의 단축평가의 모습이다. 적합한 근육의 명칭으로 옳은 것은?@chu_image25.jpg', ['극하근', '소흉근', '대흉근', '견갑하근', '견갑거근'], 3, 'p.157',
  ['극하근은 외회전근이라 단축되면 외회전이 아니라 <strong>내회전</strong>이 제한된다.', '사진은 팔을 외회전시키는 자세로, 소흉근 평가가 아니다.', '대흉근은 팔을 외전해 바닥에 닿는지 본다.',
   '어깨 90° 외전, 주관절 90° 굴곡에서 외회전했을 때 손등이 바닥에 닿지 않으면 <strong>견갑하근</strong> 단축이다. (RC야마 p.157)', '견갑거근은 목의 움직임으로 평가한다.']),
 (37, '빈칸을 순서대로 채운 것은?<br/>내전근 이완강화기법에서 의사가 환자의 ( )측 하지 사이에 서서 환자의 하지 ( )의 제한장벽을 확인한 후 중간 범위로 되돌아간다. 그 후 환자에게 숨을 들이쉬게 한 다음 숨을 멈추고 하지를 ( )시키는 방향으로 등척성 수축하도록 하며 의사는 반대 방향으로 동일한 힘을 적용한다.',
  ['건측 외전 내전', '건측 내전 외전', '환측 외전 외전', '환측 내전 외전', '환측 외전 내전'], 4, 'p.172',
  ['외전·내전 순서는 맞지만 의사는 <strong>환측</strong> 하지 사이에 선다.', '서는 쪽과 두 방향이 모두 반대다.', '환자가 힘을 주는 방향은 외전이 아니라 <strong>내전</strong>이다.', '두 방향이 바뀌었다. 장벽은 외전, 힘은 내전이다.',
   '<strong>환측</strong> 하지 사이에 서서 <strong>외전</strong> 제한장벽을 확인하고, 환자는 <strong>내전</strong> 방향으로 힘을 준다. (RC야마 p.172)']),
 (38, '비복근 이완,강화 기법에서 주동수의 접촉부위는?', ['족저근막부', '종골', '무릎 뒤쪽', '대퇴 후면', '비복근 원위부'], 0, 'p.178',
  ['주동수는 <strong>족저근막부</strong>에 접촉한다. (RC야마 p.178)', '종골은 <strong>보조수</strong>가 잡는 곳이다. (RC야마 p.178)', '주동수의 접촉부위가 아니다.', '주동수의 접촉부위가 아니다.', '주동수의 접촉부위가 아니다.']),
 (39, '우측 상부승모근의 전방섬유에 근육이완강화기법을 시행할 때, 환자의 목을 ( ) ( ) ( ) 시킨 상태로 시행한다. 빈칸에 순서대로 들어갈 말은?',
  ['신전 우측측굴 우측회전', '굴곡 좌측측굴 좌측회전', '신전 우측측굴 좌측회전', '굴곡 좌측측굴 우측회전', '신전 좌측측굴 좌측회전'], 3, 'p.146',
  ['신전이 아니라 굴곡, 우측(환측)이 아니라 좌측(건측) 측굴이다.', '건측 회전은 <strong>후방섬유</strong>다. 전방섬유는 환측(우측)으로 돌린다.', '세 방향이 모두 반대다.',
   '목을 <strong>굴곡</strong>하고 건측(좌측)으로 <strong>측굴</strong>한 뒤, 전방섬유는 환측(<strong>우측</strong>)으로 회전한다. (RC야마 p.146)', '신전이 아니라 굴곡이고, 전방섬유는 우측으로 회전한다.']),
 (40, '다음 사진과 같은 추나기법에서의 설명이 옳은 것은?@chu_image26.jpg',
  ['대퇴근막장근 이완강화기법이다.', '하지를 외회전, 내전시킨 상태에서 무릎을 굴곡, 외전, 외회전 시킨다.', '의사는 환자가 주는 힘에 대해 반대의 힘을 주어 4~6초간 등장성 원심성 수축이 일어나게 한다.', '건측 고관절과 슬관절을 굴곡시켜 신전시킨 환측 무릎 외측에 둔 양와위 자세이다.', '슬관절을 외전방향으로 등척성 수축을 하도록 하고 의사는 동일한 반대힘을 준다.'], 4, 'p.169~170',
  ['사진은 <strong>이상근</strong> 이완강화기법이다. (RC야마 p.169)', '환측 고관절을 60° 이하로 굴곡하고 슬관절을 굴곡시켜 건측 무릎 외측에 둔다. (RC야마 p.169)', '등장성 원심성이 아니라 <strong>등척성</strong> 수축이다. (RC야마 p.170)',
   '건측과 환측이 바뀌었다. 굴곡시킨 <strong>환측</strong> 다리를 신전한 <strong>건측</strong> 무릎 외측에 둔다. (RC야마 p.169)', '환자는 슬관절을 <strong>외전</strong>하는 방향으로 등척성 수축을 하고 의사는 같은 힘으로 저항한다. (RC야마 p.170)']),
]
out = ''; qn = 121
for no, stem, opts, ans, page, why in Q:
    assert len(opts) == len(why) == 5
    if '@' in stem: stem, p = stem.split('@'); stem += pic(p)
    out += mcq(f'exam_{qn}', no, stem, opts, ans, page, why); qn += 1
q = f'exam_{qn}'
out += (f'<div class="quiz-card" data-qid="{q}" data-type="short" id="quiz-{q}">\n' + head(q, 49, '주관식·서술형')
  + '<div class="quiz-stem">아침에 기상하면서 목과 어깨부위의 통증을 호소하면서 목의 가동범위가 심하게 제한되었다. 시진상 거북목(forward head)현상이 관측되며 근막기법을 시행하였다. 아래 사진에 부합하는 근막 기법을 쓰시오.' + pic('chu_image27.jpg') + '</div>\n<div class="quiz-actions">\n'
  f'<button class="quiz-btn primary btn-exp-one" data-qid="{q}" type="button">📖 모범답안·해설</button>\n<button class="quiz-btn btn-self-grade" data-qid="{q}" data-self="correct" type="button">⭕ 맞음</button>\n'
  f'<button class="quiz-btn btn-self-grade" data-qid="{q}" data-self="wrong" type="button">❌ 틀림</button>\n<button class="quiz-btn btn-reset-one" data-qid="{q}" type="button">↺ 초기화</button>\n</div>\n'
  f'<div class="quiz-feedback" data-exp="1" id="fb-{q}" style="display:none;"><div class="table-wrap" style="margin-top:6px;"><table class="tbl exp-tbl"><thead><tr><th style="width:18%;">구분</th><th style="width:82%;">내용</th></tr></thead><tbody>'
  '<tr><td class="kc"><strong>정답</strong></td><td><strong>흉쇄유돌근 이완강화기법</strong> (RC야마 p.152)</td></tr><tr><td class="kc"><strong>해설</strong></td><td>아침에 목이 안 돌아가고 거북목이 보이는 것이 단서다. 머리를 약간 신전하고 건측으로 회전해 제한장벽을 확인한다. 19·20학번 기말에도 같은 문제가 나왔다.</td></tr></tbody></table></div></div>\n</div>\n')

# exam_118 카드를 닫는 자리 바로 뒤에 넣는다
i = h.index('id="quiz-exam_118"'); tail = h.index('</section>', i)
body = h.rindex('</div></div></div>', i, tail)
pos = body + len('</div>')
h = h[:pos] + '\n' + out.rstrip('\n') + h[pos:]

sub('근육 단축평가 (20문항)</span>', '근육 단축평가 (31문항)</span>')
sub('근육 단축평가 (18) ↓', '근육 단축평가 (31) ↓')
sub('<span class="tag tag-exam">20문항 · 19·20학번</span>', '<span class="tag tag-exam">31문항 · 19·20·21학번</span>')
sub('근막추나 20문항으로 최다다.', '근막추나 31문항으로 최다다.')
sub('<strong>쇄골지 45° · 흉골지 90° · 복근지 135°</strong>(2회), 장요근 주동수', '<strong>쇄골지 45° · 흉골지 90° · 복근지 135°</strong>(3회), 장요근 주동수')
sub('압박·이완은 외전·신전·내회전, 이완·강화는 <strong>외회전</strong> 제한장벽.</td>', '압박·이완은 외전·신전·내회전, 이완·강화는 <strong>외회전</strong> 제한장벽.<br/><strong>내전근</strong>: 환측 하지 사이에 서서 장벽은 <strong>외전</strong>, 환자 힘은 <strong>내전</strong>. <strong>비복근</strong>: 주동수 <strong>족저근막부</strong>, 보조수 종골.</td>')
a = '<td>다리를 <strong>밑으로 내리는(고관절 신전)</strong> 힘 (※ 경련 주의)</td>\n</tr>\n'
sub(a, a + f'<tr>\n<td><strong>8. {H} 내전근</strong><br/><em>(21-중37)</em></td>\n<td>의사는 <strong>{H} 환측 하지 사이</strong>에 서기</td>\n<td>하지 <strong>{H} 외전</strong> 제한장벽</td>\n<td>하지를 <strong>{H} 내전</strong>하는 힘</td>\n</tr>\n'
       f'<tr>\n<td><strong>9. {H} 비복근</strong><br/><em>(21-중38)</em></td>\n<td class="has-sub-tbl"><table class="sub-tbl"><tbody><tr><th class="sub-k">주동</th><td class="sub-v"><strong>{H} 족저근막부</strong></td></tr><tr><th class="sub-k">보조</th><td class="sub-v">종골</td></tr></tbody></table></td>\n<td>발목 족배굴곡</td>\n<td>발목을 족저굴곡하는 힘</td>\n</tr>\n')
sub('근막 기법 (7종)', '근막 기법 (9종)')
open(F, 'w', encoding='utf8', newline='').write(h)
print('ok', qn)
