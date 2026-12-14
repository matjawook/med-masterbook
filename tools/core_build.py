"""Build one hidden core book (pv/core_<book>.bin) plus the encrypted link card that opens it.

A book has one or more parts (부인과 + 산과, 간계 기말 + 중간, 추나). It opens with a mind map per part
(subject -> chapter flow -> sub-topics with top-heart keywords and key formulas), then the sub-topic
summaries built by tools/sum_build.py --core (💡 why -> 📌 what to memorise -> 🔎 exam checks -> ✅ OX).
Reading notes and OX text live outside the repo. Everything is AES-GCM encrypted with the shared pv key
(KMED_PV_PW); nothing readable is committed. core_obgyn.html?b=<book> shows the book; the link card is
pv/core_link.bin on the portal (obgyn) or pv/sum_<book>.bin at the bottom of the subject page (the other books).

usage: python -X utf8 tools/core_build.py <obgyn|gan|chuna|sim|soa|shin> <part_dump.html>... [--plain preview.html]
"""
import argparse, hashlib, html as html_, json, os, re, sys
from bs4 import BeautifulSoup
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from core_exam import FULL, with_exams

OPEN = ('gan', 'chuna', 'soa', 'shin')  # books anyone may read: plain pv/core_<book>.json and a plain button on the subject page

pw = os.environ.get('KMED_PV_PW', '')
if not pw:
    sys.exit('KMED_PV_PW required')
ap = argparse.ArgumentParser()
ap.add_argument('book'); ap.add_argument('dumps', nargs='+'); ap.add_argument('--plain', default='')
a = ap.parse_args()

# part = (mind-map name, page, colour, {section id: '[short map label | ]chapter flow'}, menu label, anchor, OX file, theme, palette)
BROWN = ['#c0582f', '#8d5a3b', '#b7791f', '#a3401c', '#9c6644']
ORANGE = ['#e8590c', '#b7791f', '#c0582f', '#f08c00', '#a3401c']
GAN, CHUNA = '간계내과학_기말핵심_기출마스터북.html', '추나의학_기말핵심_기출마스터북.html'
SIM, SOA, SHIN = '심계내과학_기말핵심_기출마스터북.html', '소아과_기말핵심_기출마스터북.html', '신계내과학_기말핵심_기출마스터북.html'
BOOKS = {
    'obgyn': ('부인과 · 산과', 'pv/core_link.bin', '<a href="./산과_기말핵심_기출마스터북.html#san-fc">🃏 산과 탕치기 플래시카드 열기 →</a>', [
        ('부인과', '부인과_기말핵심_기출마스터북.html', '#7a4a2e', {
            'sec-w10': '외음부 증상 4가지: 陰痛(음통) → 陰瘡(음창) → 陰痒(음양) → 陰冷(음냉)',
            'sec-w11': '감염: STI 역학·원인체 → 박테리아(매독) → 바이러스·원충 → 급성 PID(후유증·진단·감별·항생제)',
            'sec-w12': '만성 PID → 덩어리 癥瘕(징가) → 자궁근종 → 자궁목암(CIN·병기)',
            'sec-w13': '부인암: 자궁내막암·육종 → 난소종양(낭종·상피성·병기) → GTD/GTT → 완화의료·냉증',
            'sec-w14': '유방(해부·감별 → 종양·乳癖(유벽)) → 비뇨부인과(해부 → 과민성방광·요실금·UTI → 陰挺(음정))',
        }, '부인과', 'cb-bu', 'bu', 'sj-gyn', BROWN),
        ('산과', '산과_기말핵심_기출마스터북.html', '#d9480f', {
            'sec-w9': '분만이 막힘(골반·연조직) → 難産(난산) 변증 3형 → 胞衣不下(포의불하) → 산후병 총론(삼병·삼충·삼급·삼심·삼금)',
            'sec-w10': '출산 직후: 오로가 안 멈춤 / 안 나옴 → 아침통(산후복통) → 산욕기 감염 → 산후발열',
            'sec-w11': '신경·정신: 경증·탄탄 → 정신이상·실면 → 장: 대변난·설사',
            'sec-w12': '비뇨기: 임통 vs 불통 vs 빈삭·실금 → 산후풍(3대 계통·진단기준)',
            'sec-w13': '몸 전체: 신통·요통 → 혈훈·허로·자한도한·부종 → 유방 병증(결유·유즙자출·유옹)',
        }, '산과', 'cb-san', 'san', 'sj-obs', ORANGE),
    ]),
    'gan': ('간계내과', 'pv/sum_gan.bin', f'<a href="./{GAN}">← 간계내과 기출마스터북으로</a>', [
        ('간계 기말', GAN, '#d9480f', {
            'sec-ch1': '철결핍빈혈 | 빈혈 정의·Hb 기준 → 철이 들어와 저장되는 길 → 철결핍빈혈 검사 → 변증 2형',
            'sec-ch2': '거대·재생불량 | DNA 재료 부족(B₁₂·엽산) → 크기만 큰 피 → 골수가 빈 재생불량빈혈 → 범혈구감소 감별',
            'sec-ch3': '용혈빈혈 | 혈관 안에서 깨지나, 밖에서 깨지나 → 타고난 것(HS·G6PD) → 얻은 것(PNH·AIHA) → 변증 3형',
            'sec-ch4': '출혈·적혈구증가 | 피를 잃은 병(급성·만성 실혈) ↔ 피가 넘치는 병(진성적혈구증가증, Hct 45%)',
            'sec-ch5': '백혈병 | 급성·만성 × 골수성·림프성 4칸 → MPO·필라델피아 염색체 → 관해 기준 → 변증 5형',
            'sec-ch6': '림프종·골수종 | Reed-Sternberg 세포가 있나(HD/NHL) → 병기 → 뼈에 구멍(골수종) → MCV로 빈혈 총정리',
            'sec-ch7': '출혈질환 | 호중구 부족(ANC) → MF·MDS → 출혈 검사 4종 → ITP → HSP → 혈우병 → DIC',
        }, '기말 범위', 'cb-fin', 'gan1', 'sj-obs', ORANGE + ['#8d5a3b', '#d9480f']),
        ('간계 중간', GAN, '#7a4a2e', {
            'sec-m1': '지방간·알코올 | 지방간 이름 바뀜(MASLD) → 알코올 흡수·대사 → 지방간 → 간염 → 간경변 → 금주·금주침',
            'sec-m2': '간경변 | 간경변 원인·형태 → Child-Pugh 점수 계산 → 한방 4형 → 식이·섭생',
            'sec-m3': '간경변 합병증 | 문맥압이 오르면: 토혈(정맥류) · 발열 복통(SBP) · 소변 감소(간신증후군) · 헛소리(간성뇌병증)',
            'sec-m4': '간암 | 누구를 검진하나 → 영상으로 확진 → 병기 → 치료 고르기 → 변증',
            'sec-m5': '감염·자가면역 | 감염(농양·흡충·매독) → 자가면역(항체) → 쌓이는 병(구리·철·단백)',
            'sec-m6': '담도 | 담도 구조·초음파 → 돌(담석) → 염증(담낭염) → 암 → 자가면역(PBC·PSC)',
            'sec-m7': '혈액 기초 | 어디서 만드나 → 적혈구·백혈구·혈소판 → 지혈 1차·2차 → 비타민 K → 수혈 부작용',
        }, '중간 범위 (기말에도 출제)', 'cb-mid', 'gan2', 'sj-gyn', BROWN + ['#7a4a2e', '#c0582f']),
    ]),
    'chuna': ('추나의학', 'pv/sum_chuna.bin', f'<a href="./{CHUNA}">← 추나의학 기출마스터북으로</a>', [
        ('추나의학', CHUNA, '#d9480f', {
            'sec-ch1': '골반부 | 골반 검사로 돌아간 쪽 찾기 → 치료 순서 → 치골 → 장골 → 천골',
            'sec-ch2': '체간부 | X-ray 계측 → 비중위·중위 움직임 → 요추 측와위 3기법 비교 → COX → 흉추',
            'sec-ch3': '두경부 | 경추 각도·X-ray → 경추 신연(45°·15°) → JS 신연 → 턱관절 단무지',
            'sec-ch4': '상지 | 견완관절 7단계 → 견갑흉부 → 요수근관절 3단계(고정하는 손 vs 움직이는 손)',
            'sec-ch5': '하지 | 고관절 각도 → 관절놀이 vs 관절순 → 족근중족관절 4단계',
            'sec-ch6': '근막 | 공통 순서(장벽 → 복귀 → 등척성 → 스트레칭) → 근육마다 자세·주동수·보조수만 바꿔 끼우기',
        }, '추나의학', 'cb-chu', 'chuna', 'sj-obs', ORANGE + ['#8d5a3b']),
    ]),
    'sim': ('심계내과', 'pv/sum_sim.bin', f'<a href="./{SIM}">← 심계내과 기출마스터북으로</a>', [
        ('심계 앞', SIM, '#d9480f', {
            'sec-ch1': '중풍 | 정의 빈칸 → 의식이 있나(중경락/중장부) → 변증 5형 → 급성기 처치 → 구급약·칠처혈',
            'sec-ch2': '항혈전제 | 정맥·심방 혈전은 항응고제 ↔ 동맥 혈전은 항혈소판제',
            'sec-ch3': '치매 | 간기울결 → 담 → 치매 → 병변은 뒤쪽 피질이냐 앞쪽 피질하냐 → 약(G1·NMDA)',
            'sec-ch4': '비증·감각 | 아픈 병(비증 → 선통) → 둔한 병(마목) → 감각이 없어진 모양 → 신경통',
            'sec-ch5': '위·진전·궐 | 힘이 빠짐(위증) → 떨림(진전) → 쓰러짐·손발 차가움(궐증) → 의식장애',
        }, '9~10주차', 'cb-sim1', 'sim1', 'sj-obs', ORANGE),
        ('심계 뒤', SIM, '#7a4a2e', {
            'sec-ch6': '뇌경색 영상 | CT·MRI 밝기 → DWI와 ADC → 살릴 수 있는 곳(PWI > DWI) → 막힌 혈관 자리',
            'sec-ch7': '출혈·종양 | 별 모양(지주막하) · 초승달(경막하) · 볼록렌즈(경막외) → 수두증 → 사진 판독',
            'sec-ch8': '감염·파킨슨 | 수막염·길랑-바레 → ALS에 없는 것 → 파킨슨 4증상·단백질 갈래 → 근이완제',
            'sec-ch9': '말초·뇌전증 | 손 모양으로 신경 찾기 → 근무력증 vs 램버트-이튼 → 발작 종류 → 항경련제',
            'sec-ch10': '면역 | 항원을 누가 보여 주나 → 과민반응 4형 → 쇼크 3약 → 면역억제제가 막는 단계',
            'sec-ch11': '15주차 본초 | 별갑·반하·오수유·빈랑 → 짝이 되는 약 → 분심기음·변제심기음·연년반하탕',
        }, '11~15주차', 'cb-sim2', 'sim2', 'sj-gyn', BROWN + ['#7a4a2e']),
    ]),
    'soa': ('소아과', 'pv/sum_soa.bin', f'<a href="./{SOA}">← 소아과 기출마스터북으로</a>', [
        ('소아 앞', SOA, '#d9480f', {
            'sec-ch1': '황달 | 간 앞이냐 뒤냐(간접/직접) → 언제 노래졌나 → 양황·음황 → 용혈·담도폐쇄',
            'sec-ch2': '간염·간담 | 전염 길(A·E 입, B·C·D 피) → 변증시치 → 윌슨·라이 → 통증 자리·RUCAM',
            'sec-ch3': '부종·혈뇨 | 사구체성 vs 요로성 → 부은 자리로 6형 → 아프지 않은 백탁·혈뇨 → 융폐',
            'sec-ch4': '신장·요로 | 1~2주 뒤 혈뇨(APSGN) vs 1~2일(IgA) vs 단백뇨(신증후군) → 신부전 → 임증 → 요로감염',
            'sec-ch5': '배뇨·산증 | 소변빈삭 → 유뇨증(소변량으로 구별) → 산증(들어가나) → 외성기',
        }, '9~11주차', 'cb-soa1', 'soa1', 'sj-obs', ORANGE),
        ('소아 뒤', SOA, '#7a4a2e', {
            'sec-ch6': '면역질환 | 6주 관절염(JRA) → 나비 발진(SLE) → 5일 열(가와사키) → 다리 자반(HSP) → 면역결핍',
            'sec-ch7': '골격·골절 | 아이 뼈의 특징 → 척추 → 고관절은 나이로 → 무릎 → 성장판 골절 → 팔 빠짐',
            'sec-ch8': '기형·근신경 | 왜소증 → 여아에 많은 DDH → 위증 4형·근디스트로피 → 근무력증·길랑-바레',
            'sec-ch9': '비만·성장 | 비만 기준 숫자 → 성장장애 네 칸(성장속도·골연령·부모 키·IGF-1)',
            'sec-ch10': '내분비 | 두꺼운 혀(크레틴) → 항진증 변증 → 성조숙(여 8·남 9세) → 당뇨·소갈',
        }, '11~14주차', 'cb-soa2', 'soa2', 'sj-gyn', BROWN),
    ]),
    'shin': ('신계내과', 'pv/sum_shin.bin', f'<a href="./{SHIN}">← 신계내과 기출마스터북으로</a>', [
        ('신계내과', SHIN, '#d9480f', {
            'sec-s1': '내분비 생리 | 호르몬이 붙는 곳 → 시상하부·뇌하수체·표적기관 → 독립 기관 3개 → 칼슘 조절 3인자',
            'sec-s2': '뇌하수체·다뇨 | 선종 → 쿠싱병·프로락틴 → 시한증후군 → 다뇨 3종(삼투압 비교) → 단순갑상선종',
            'sec-s3': '갑상선 기능 | 항진(그레이브스) ↔ 저하 → 아픈 갑상선염(아급성) vs 안 아픈 갑상선염',
            'sec-s4': '결절·부갑상선 | 하시모토 → 결절·암(FNA) → 영류 → 부갑상선·뼈 → 위증 원문',
            'sec-s5': '당뇨·부신·대사 | 당뇨 기준 숫자 → 합병증 → 소갈 원문 → 부신 4병 → 대사증후군·골다공증·통풍',
        }, '신계내과', 'cb-shin', 'shin', 'sj-obs', ORANGE),
    ]),
}
BOOK, LINK_FILE, EXTRA, SUBJ = BOOKS[a.book]
# map labels for cards whose title is too long to shorten by rule
LEAF = {'c1-ida-km': '철결핍빈혈 변증', 'c2-megalo-km': '거대적혈모구 변증', 'c4-bleed': '출혈성 빈혈', 'c6-myeloma': '다발성 골수종', 'c7-neutropenia': '호중구감소증', 'c7-hsp': 'IgA 혈관염(HSP)',
        'm3-2': '간성뇌병증', 'c3-tmj': '턱관절(TMJ)', 'c4-wrist': '완관절',
        'c1-anemia-intro': '빈혈 기준·기전', 'c1-iron-meta': '철대사·TIBC', 'c1-ida-clinic': '철결핍빈혈 검사', 'c2-aplastic': '재생불량빈혈',
        'c3-hemo-basic': '혈관내·외 용혈', 'c3-pnh-aiha': 'PNH·AIHA', 'c3-hemo-km': '용혈빈혈 변증', 'c4-pv': '적혈구증가증(PV)', 'c4-pv-km': 'PV 변증',
        'c5-leukemia-tx': '관해 기준·변증', 'c6-lymphoma': '호지킨 vs 비호지킨', 'c6-lymphoma-km': '림프종 변증', 'c7-mf-mds': 'MF·MDS', 'c7-bleed-purpura': 'vWD·자반증 분류',
        'c7-itp': 'ITP', 'c7-hemophilia': '혈우병·응고검사', 'c7-vascular-dic': 'DIC·혈관질환',
        'm1-1': '지방간 새 이름(MASLD)', 'm1-2': '알코올 약리', 'm1-3': '알코올 대사', 'm1-4': '알코올 간질환·금주침', 'm2-1': '간경변 분류', 'm2-2': 'Child-Pugh',
        'm2-3': '간경변 변증 4형', 'm2-4': '식이·섭생', 'm3-1': '정맥류·SBP·간신증후군', 'm4-1': '간암 검진·진단', 'm4-2': '간암 치료·변증', 'm5-1': '농양·흡충·매독',
        'm5-2': '자가면역·윌슨병', 'm6-1': '담도 구조·초음파', 'm6-2': '담석 종류', 'm6-3': '담낭염 변증 3형', 'm6-5': 'PBC vs PSC', 'm7-1': '조혈·혈구', 'm7-2': '지혈·응고', 'm7-3': '빈혈·수혈·검사',
        'c1-pelvis-dx': '골반 진단·치료 순서', 'c1-pelvis-tech': '치골·장골·천골 기법', 'c2-lumbar-dx': 'X-ray·움직임 검사', 'c2-lumbar-cox': '요추 기법·COX', 'c2-thoracic': '흉추 기법',
        'c3-cervical-dx': '경추 각도·X-ray', 'c3-cervical-tech': '경추 신연·JS', 'c4-shoulder': '견완·견갑흉부', 'c5-hip-ankle': '고관절·족관절', 'c6-myofascial': '이완강화기법 9종',
        'c1-def': '중풍·Stroke 정의', 'c1-patho': '병인·오장절증', 'c1-pattern': '변증 5형', 'c1-sx': '급성기 처치', 'c1-acu': '구급약·칠처혈', 'c2-anticoag': '항응고제', 'c2-antiplatelet': '항혈소판제', 'c3-dementia-km': '치매 변증', 'c3-dementia-drug': '치매 약',
        'c4-pain': '비증·마목', 'c4-sensory': '감각장애 모양', 'c4-neuralgia': '신경통', 'c5-wi': '위증', 'c5-tremor': '진전', 'c5-gwol': '궐증·레이노', 'c5-coma': '의식장애', 'c6-basic': 'CT·MRI 기초', 'c6-infarct-time': 'DWI·ADC·PWI',
        'c6-territory': '경색 자리·종류', 'c7-hemorrhage': 'SAH·SDH·EDH', 'c7-mass': '종양·수두증', 'c7-tests': '판독 Test 1~6', 'c8-infect': '수막염·길랑-바레', 'c8-als-ms': 'ALS·MS', 'c8-pd': '파킨슨병', 'c8-etc': '무도병·근이완제', 'c9-pns-mg': '손 모양·근무력증',
        'c9-epilepsy-class': '발작 분류', 'c9-aed': '항경련제', 'c10-imm-basic': 'MHC·과민반응', 'c10-imm-drugs': '면역억제제·쇼크', 'c11-herbs': '본초 4종', 'c11-herb-pairs': '약대·대표 처방', 'c11-rx3': '처방 3종 비교', 'c1-jaundice': '빌리루빈 대사', 'c1-neo-jaundice': '신생아 황달',
        'c1-jaundice-km': '양황·음황', 'c1-hemolytic': '용혈·담도폐쇄', 'c2-hep-virus': '바이러스 간염', 'c2-hep-km': '간염 변증', 'c2-etc-liver': '윌슨병·라이', 'c2-gb-dili': '담석·췌장염·DILI', 'c3-renal-exam': '소변 검사', 'c3-edema': '부종 치료원칙', 'c3-edema-type': '부종 6형',
        'c3-urine-km': '소변백탁', 'c3-hematuria': '혈뇨·융폐', 'c4-glom-1': '급성 사구체신염', 'c4-nephrotic': '신증후군', 'c4-glom-2': 'IgA 신병증', 'c4-rf': '신부전', 'c4-uti-vur': '임증', 'c4-uti-stone': '요로감염·역류', 'c5-voiding': '소변빈삭',
        'c5-enuresis': '유뇨증', 'c5-hernia': '산증', 'c5-genital': '외성기', 'c6-immune': '면역 개요', 'c6-jra-sle': 'JRA', 'c6-sle': 'SLE', 'c6-kawasaki': '가와사키·HSP', 'c6-deficiency': '면역결핍', 'c7-bone-char': '아이 뼈 특징',
        'c7-spine': '척추 질환', 'c7-hip-knee': '고관절 4질환', 'c7-knee': '무릎 통증', 'c7-fracture': '성장판 골절', 'c7-elbow-sprain': '요골두 아탈구', 'c8-genetic-ddh': '왜소증·골형성', 'c8-ddh': 'DDH', 'c8-muscle-nerve': '위증·근디스트로피', 'c8-mg-nerve': '근무력증·길랑-바레',
        'c9-obesity': '소아비만', 'c9-growth': '성장장애', 'c10-thyroid-para-adrenal': '갑상선·부신', 'c10-puberty-dm': '성조숙·당뇨', 's1-endo-basic': '호르몬·뇌하수체·부신', 's1-thyroid-ca': '갑상선·칼슘·췌장', 's2-pituitary': '선종·쿠싱병·시한', 's2-di-goiter': '요붕증·단순갑상선종', 's3-hyper-hypo': '항진증 vs 저하증',
        's3-thyroiditis': '아급성 갑상선염', 's4-hashi-cancer': '하시모토·결절·영류', 's4-para-bone': '부갑상선·위증', 's5-dm-sogal': '당뇨·소갈', 's5-adrenal-meta': '부신·대사·통풍'}
if len(a.dumps) != len(SUBJ):
    sys.exit(f'{a.book} needs {len(SUBJ)} dumps')
DUMPS = [open(x, encoding='utf-8').read() for x in a.dumps]
STOP = {'정의', '제외', '검사', '치료', '기전', '임상증상', '위험요인', '병기', '진단', '원인', '증상', '급성', '만성', '요실금', '해부·발생', '발달·위험', '수술·항호르몬요법'}


def txt(e):
    return ' '.join(e.get_text(' ').split())


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def clip(s, n):
    return s if len(s) <= n else s[:n - 1].rstrip() + '…'


def hearts(e):
    runs = [len(r) for r in re.findall('♥+', e.get_text())]
    return min(max(runs), 3) if runs else 0


def clean(s):
    return re.sub(r'\s+', ' ', s.replace('♥', '').replace('🔥', '')).strip(' ·')


def leaves(card):
    hd = card.find('div', class_='card-header', recursive=False)
    title = clean(txt(hd.find('span'))) if hd and hd.find('span') else ''
    rx = ''
    for t in (hd.select('.tag') if hd else []):
        if '💊' in t.get_text() and re.search(r'[\u3400-\u9fff]+\([가-힣]', t.get_text()):
            rx = clean(txt(t).replace('💊', ''))  # formula names only, not generic tag labels
    kws = {3: [], 2: [], 1: []}
    for tr in card.select('tr'):
        if tr.find_parent(class_=re.compile(r'exam-ana-card|quiz-card|quiz-feedback')):
            continue
        cells = tr.find_all(['th', 'td'], recursive=False)
        if len(cells) < 2:
            continue
        h = hearts(cells[0]) or hearts(tr)
        if not h:
            continue
        lab = re.split(r'\s+\(', clean(txt(cells[0])))[0]
        lab = clip(re.sub(r'^([①-⑩]|\d+\.)\s*', '', lab), 22)
        if lab in STOP or len(lab) <= 2:
            continue
        if lab and all(lab not in v for v in kws.values()):
            kws[h].append(lab)
    pick = (kws[3] + kws[2])[:5] or kws[1][:3]
    return title, rx, pick


import math


def short(t, n):
    t = re.sub(r'^M?\d+(-\d+)?\.\s*', '', t)
    t = re.split(r' · | — |: | \(', t)[0].strip()
    t += ')' * (t.count('(') - t.count(')'))  # '陰痒(음양: …)' split at ':' -> close the paren
    if len(t) > n and '(' in t:  # drop a trailing parenthetical rather than cutting inside it
        t = re.sub(r'\([^()]*(\([^()]*\))?[^()]*\)?$', '', t).strip() or t
    if len(t) > n:
        t = t[:n - 1].rstrip()
        if t.count('(') > t.count(')'):
            t = t[:t.rindex('(')].rstrip()
        t += '…'
    return t


def tw(t, fs):
    # rough rendered width: Hangul/Hanja ~1em, ASCII ~0.55em
    return sum(fs * (0.55 if ord(ch) < 0x1100 else 0.98) for ch in t)


def radial(name, col, chs):
    """chs = [(chapter_label, color, [leaf_label, ...]), ...] -> SVG spider map with the subject in the centre."""
    L = sum(len(c[2]) for c in chs) or 1
    RX1, RY1, RX2, RY2 = 215, 165, 375, 285
    out, k = [], 0
    nodes = []
    for ci, (lab, c, lvs) in enumerate(chs):
        angs = []
        for lv in lvs:
            th = math.radians(-90 + (k + 0.5) * 360 / L); k += 1
            angs.append(th)
        ca = math.atan2(sum(math.sin(t) for t in angs), sum(math.cos(t) for t in angs)) if angs else 0
        cx, cy = RX1 * math.cos(ca), RY1 * math.sin(ca)
        out.append(f'<path d="M0,0 Q{cx * 0.45:.0f},{cy * 0.9:.0f} {cx:.0f},{cy:.0f}" stroke="{c}" stroke-width="4" fill="none" stroke-linecap="round" opacity="0.85"/>')
        for t, lv in zip(angs, lvs):
            lx, ly = RX2 * math.cos(t), (RY2 + (24 if abs(math.cos(t)) < 0.2 else 0)) * math.sin(t)  # lift the crowded poles
            mx, my = (cx + lx) / 2 + (cy - ly) * 0.08, (cy + ly) / 2 - (cx - lx) * 0.08
            out.append(f'<path d="M{cx:.0f},{cy:.0f} Q{mx:.0f},{my:.0f} {lx:.0f},{ly:.0f}" stroke="{c}" stroke-width="1.8" fill="none" opacity="0.55"/>')
            right = math.cos(t) >= -0.05
            anchor = 'start' if right else 'end'
            tx = lx + (11 if right else -11)
            nodes.append(f'<circle cx="{lx:.0f}" cy="{ly:.0f}" r="6" fill="{c}"/>'
                         f'<text x="{tx:.0f}" y="{ly + 6:.0f}" text-anchor="{anchor}" class="mm-lt">{esc(lv)}</text>')
        w = tw("00 " + lab, 19) + 30
        nodes.append(f'<g><rect x="{cx - w / 2:.0f}" y="{cy - 20:.0f}" width="{w:.0f}" height="40" rx="20" fill="{c}"/>'
                     f'<text x="{cx:.0f}" y="{cy + 7:.0f}" text-anchor="middle" class="mm-ct">{ci + 1:02d} {esc(lab)}</text></g>')
    w = tw(name, 28) + 50
    nodes.append(f'<rect x="{-w / 2:.0f}" y="-32" width="{w:.0f}" height="64" rx="32" fill="{col}" class="mm-rootc"/>'
                 f'<text x="0" y="10" text-anchor="middle" class="mm-rt">{esc(name)}</text>')
    return ('<div class="mm-svg"><svg viewBox="-720 -350 1440 700" role="img" aria-label="' + esc(name) + ' 마인드맵">'
            + ''.join(out) + ''.join(nodes) + '</svg></div>')


mm = ['<div class="mm">']
for (name, page, col, flows, _, _, _, theme, PAL), dump in zip(SUBJ, DUMPS):
    shown = {i: html_.unescape(re.sub('<[^>]+>', '', t)) for i, t in re.findall(r'<section class="cc" data-id="([^"]+)"><h3>(.*?)</h3>', dump)}
    soup = BeautifulSoup(open(page, encoding='utf-8').read(), 'html.parser')
    secs = [sec for sec in soup.select('section.section-block') if sec.get('id') in flows]
    chs, detail, steps = [], [], []
    for ci, sec in enumerate(secs):
        c = PAL[ci % len(PAL)]
        h2 = re.sub(r'^\d{1,2}\s+', '', txt(sec.find('h2')))
        lab, flow = ([''] + flows[sec['id']].split(' | '))[-2:]
        lvs = []
        detail.append(f'<div class="mm-ch" style="--c:{c};"><div class="mm-ch-h"><span class="mm-no" style="background:{c};">{ci + 1:02d}</span>{esc(h2)}</div>')
        detail.append(f'<div class="mm-flow">🧭 {esc(flow)}</div><div class="mm-leaves">')
        for card in sec.select('div.card'):
            if card.find_parent('div', class_='card') or 'exam-ana-card' in card.get('class', []):
                continue
            if card.get('class') and any('quiz' in x for x in card.get('class')):
                continue
            title, rx, kws = leaves(card)
            if card.get('id') not in shown:
                continue
            title = shown[card['id']]
            lvs.append(LEAF.get(card['id']) or short(title, 13))
            kw = ''.join(f'<span class="mm-kw">{esc(k)}</span>' for k in kws)
            detail.append(f'<div class="mm-leaf"><div class="mm-leaf-t">{esc(clip(title, 46))}</div>'
                          + (f'<div class="mm-kws">{kw}</div>' if kw else '')
                          + (f'<div class="mm-rx">💊 {esc(clip(rx, 70))}</div>' if rx else '') + '</div>')
        detail.append('</div></div>')
        chs.append((lab or short(h2, 10), c, lvs))
        steps.append(lab or clip(re.split(r' · | — ', h2)[0], 22))
    strip = ' <span class="mm-arr">→</span> '.join(
        f'<span class="mm-step" style="border-color:{PAL[i % len(PAL)]};">{i + 1:02d} {esc(x)}</span>'
        for i, x in enumerate(steps))
    mm.append(f'<div class="mm-subj {theme}">{radial(name, col, chs)}<div class="mm-strip">🧭 흐름 · {strip}</div>'
              f'<details class="mm-det"><summary>가지별 상세 (♥ 키워드 · 💊 처방)</summary>{"".join(detail)}</details></div>')
mm.append('</div>')


def body_of(h):
    i = h.index('<div class="card-body">') + len('<div class="card-body">')
    # a dropped ★ leaves '( 기출' / 'SE )' behind
    return re.sub(r'\((?: +)(?=[가-힣])|(?<=\w) +(?=\))', lambda m: '(' if m.group()[0] == '(' else '', h[i:h.rindex('</div>')])


# --- OX concept check: one quiz block per sub-topic, text kept outside the repo (../kmed-private/core_ox_*.txt) ---
FORM = {}
for _s in SUBJ:
    for _h, _k in re.findall(r'([一-鿿]{3,9})\(([가-힣]{3,9})\)', open(_s[1], encoding='utf-8').read()):
        if len(_h) == len(_k) and _k[-1] in '탕산환음전단방' and _k != '이음전':
            FORM.setdefault(_k, {}).setdefault(_h, 0)
            FORM[_k][_h] += 1
FORM = {k: max(v, key=v.get) for k, v in FORM.items()}
FORM_RE = re.compile(r'(?<![가-힣(])(' + '|'.join(sorted(FORM, key=len, reverse=True) or ['(?!)']) + r')')
ox_total = {'O': 0, 'X': 0}


def ox_text(t):
    t = FORM_RE.sub(lambda m: f'{FORM[m[1]]}({m[1]})', t).replace('&', '&amp;').replace('<', '&lt;')
    return re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)


def okey(q):
    return hashlib.md5(q.encode()).hexdigest()[:8]


def with_ox(body, path):
    sets, cur = {}, None
    for ln in open(path, encoding='utf-8').read().splitlines():
        ln = ln.strip()
        if not ln or ln.startswith(';'):
            continue
        if ln.startswith('#'):
            cur = sets.setdefault(ln[1:], [])
            continue
        a, q, x = ln.split('|')
        assert a in 'OX' and q and x, ln
        cur.append((a, q, x))
    ids = re.findall(r'<section class="cc" data-id="([^"]+)">', body)
    if set(ids) != set(sets):
        sys.exit(f'{path}: sub-topics and OX sets differ: {set(ids) ^ set(sets)}')

    def add(m):
        its = sorted(sets[m[1]], key=lambda z: okey(z[1]))  # stable shuffle, so O/X does not alternate
        o = [f'<div class="ox-set"><div class="cc-h ox-h">✅ 개념 확인 OX <small class="ox-c">0 / {len(its)}</small><button type="button" class="ox-again">다시 풀기</button></div>']
        for i, (a, q, x) in enumerate(its, 1):
            ox_total[a] += 1
            o.append(f'<div class="ox" data-k="{okey(q)}" data-a="{a}"><div class="ox-q"><span class="ox-n">{i}</span><span>{ox_text(q)}</span></div>'
                     '<div class="ox-b"><button type="button" data-v="O" aria-label="맞다">O</button><button type="button" data-v="X" aria-label="틀리다">X</button></div>'
                     f'<div class="ox-x"><b>정답 {a}</b> {ox_text(x)}</div></div>')
        return m[0][:-len('</section>')] + ''.join(o) + '</div></section>'
    return re.sub(r'<section class="cc" data-id="([^"]+)">.*?</section>', add, body, flags=re.S)


bodies = [with_ox(body_of(d), f'../kmed-private/core_ox_{p[6]}.txt') for p, d in zip(SUBJ, DUMPS)]


def with_figs(bodies, path):
    """put photos under the row heading; path = [{sec, has: text found in that one row, name, imgs, size}]"""
    if not os.path.exists(path):
        return bodies
    for f in json.load(open(path, encoding='utf-8')):
        hits = []
        for bi, b in enumerate(bodies):
            i = b.find(f'<section class="cc" data-id="{f["sec"]}">')
            if i < 0:
                continue
            i = b.index('cc-t">', i)  # skip the 💡 key table
            for m in re.finditer(r'<tr><th.*?</tr>', b[i:b.index('</section>', i)], flags=re.S):
                if f['has'] in re.sub(r'<button.*?</button>', '', m[0], flags=re.S) and not re.search('🎯|⚖|⚠', m[0].split('</th>')[0]):
                    hits.append((bi, i + m.start() + m[0].index('</th>')))
        if len(hits) != 1:
            sys.exit(f'{path}: {len(hits)} rows for {f["sec"]} {f["has"]!r}')
        bi, at = hits[0]
        name = html_.escape(f['name'])
        fig = (f'<button type="button" class="cc-fig{" cc-tall" if f["size"][0][1] > f["size"][0][0] * 1.1 else ""}" aria-label="{name} 사진 크게 보기">'
               + ''.join(f'<img src="{u}" width="{w}" height="{h}" alt="{name}"/>' for u, (w, h) in zip(f['imgs'], f['size'])) + '</button>')
        bodies[bi] = bodies[bi][:at] + fig + bodies[bi][at:]
    return bodies


bodies = with_figs(bodies, f'../kmed-private/core_figs_{a.book}.json')
if a.book != 'obgyn':  # past-exam lines under the rows (부인과·산과 is over, left as it was)
    for i, p in enumerate(SUBJ):
        bodies[i], n = with_exams(bodies[i], p[1], a.book)
        print(p[0], '기출', n)
ox_n = sum(ox_total.values())


def with_toc(body, subj, anchor):
    """give chapters / sub-topics ids and return (body, its part of the jump menu)"""
    out, n = [f'<a class="toc-s" href="#{anchor}">{subj}</a>'], 0

    def add(m):
        nonlocal n
        if m[1] is not None:
            n += 1
            out.append(f'<a class="toc-c" href="#{anchor}-{n}">{m[1]}</a>')
            return f'<div class="cc-ch" id="{anchor}-{n}">{m[1]}</div>'
        t = re.sub('<[^>]+>', '', m[3])
        out.append(f'<a href="#{m[2]}"><span>{t}</span><small></small></a>')
        return f'<section class="cc" id="{m[2]}" data-n="{subj.split(" (")[0]} {t.split(".")[0]}"><h3>{m[3]}</h3>'
    body = re.sub(r'<div class="cc-ch">(.*?)</div>|<section class="cc" data-id="([^"]+)"><h3>(.*?)</h3>', add, body)
    return body, '<div class="toc-col">' + ''.join(out) + '</div>'


bodies, tocs = zip(*(with_toc(b, p[4], p[5]) for p, b in zip(SUBJ, bodies)))

CSS = '''<style>
.cc, .cc-ch { scroll-margin-top: 60px; } .cb-nav { align-items: center; }
.cb-nav button { font: inherit; font-size: 0.84em; font-weight: 700; color: inherit; padding: 6px 13px; border-radius: 999px; background: var(--card); border: 1px solid var(--line); box-shadow: var(--shadow); cursor: pointer; }
.cb-nav button:hover { border-color: var(--accent); } .cb-nav .cb-open { background: var(--accent); border-color: var(--accent); color: #fff; } .cb-where:not(:empty)::before { content: " · "; } .cb-step { margin-left: auto; display: flex; gap: 6px; }
@media (prefers-color-scheme: dark) { .cb-nav .cb-open { color: #1a1714; } }
.toc { position: absolute; top: 100%; left: 0; right: 0; display: grid; grid-template-columns: 1fr 1fr; gap: 0 18px; max-height: min(74vh, 640px); overflow-y: auto; overscroll-behavior: contain; padding: 4px 14px 14px; background: var(--card); border: 1px solid var(--line); border-radius: 14px; box-shadow: 0 12px 32px rgba(0, 0, 0, 0.18); } .toc[hidden] { display: none; } .toc:not(:has(.toc-col + .toc-col)) { grid-template-columns: 1fr; }
.cb-nav .toc a { display: flex; gap: 8px; justify-content: space-between; align-items: baseline; padding: 7px 8px; border: 0; border-radius: 8px; background: none; box-shadow: none; font-size: 0.86em; font-weight: 500; line-height: 1.45; }
.cb-nav .toc a:hover, .cb-nav .toc a.cur { background: var(--accent-soft); color: var(--accent); } .cb-nav .toc a.cur { font-weight: 700; }
.cb-nav .toc a.toc-s { position: sticky; top: -4px; background: var(--card); font-size: 1em; font-weight: 800; color: var(--accent); border-bottom: 2px solid var(--line); border-radius: 0; padding: 10px 8px 7px; }
.cb-nav .toc a.toc-c { margin-top: 8px; font-weight: 800; background: var(--soft); } .toc small { flex: none; color: var(--muted); font-size: 0.88em; } .toc small.full { color: #2b8a3e; font-weight: 700; } .toc small.full::before { content: "✓ "; }
@media (max-width: 620px) { .toc { grid-template-columns: 1fr; max-height: 72vh; } .cb-nav > a { display: none; } .cb-nav .toc a { padding: 9px 8px; } }
.ox-set { margin-top: 14px; border: 1px solid var(--line); border-radius: 12px; background: var(--card); padding: 2px 14px 6px; }
.ox-h { display: flex; align-items: center; gap: 8px; } .ox-again { margin-left: auto; font: inherit; font-size: 0.86em; font-weight: 600; color: var(--muted); background: none; border: 0; padding: 6px 2px; cursor: pointer; text-decoration: underline; }
.ox { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; align-items: center; padding: 10px 0; border-top: 1px solid var(--line); }
.ox-q { display: flex; gap: 8px; line-height: 1.6; word-break: keep-all; overflow-wrap: anywhere; } .ox-n { color: var(--muted); font-size: 0.85em; min-width: 1.1em; padding-top: 0.15em; }
.ox-b { display: flex; gap: 6px; } .ox-b button { width: 44px; height: 40px; border-radius: 10px; border: 1px solid var(--line); background: var(--soft); color: var(--fg); font: inherit; font-weight: 800; cursor: pointer; }
.ox-b button:hover { border-color: var(--accent); } .ox.done .ox-b button { cursor: default; opacity: 0.45; }
.ox.done .ox-b button.hit { opacity: 1; background: #2b8a3e; border-color: #2b8a3e; color: #fff; } .ox.bad .ox-b button.miss { opacity: 1; background: #c92a2a; border-color: #c92a2a; color: #fff; }
.ox-x { display: none; grid-column: 1 / -1; background: var(--soft); border-radius: 8px; padding: 7px 11px; font-size: 0.93em; line-height: 1.6; word-break: keep-all; } .ox.done .ox-x { display: block; }
.ox-x > b { margin-right: 5px; color: #2b8a3e; } .ox.bad .ox-x > b { color: #e03131; }
.ox-bar { display: flex; flex-wrap: wrap; align-items: center; gap: 8px 10px; margin: 0 0 14px; padding: 10px 14px; border: 1px solid var(--line); border-radius: 12px; background: var(--card); font-size: 0.92em; }
.ox-bar button { font: inherit; font-size: 0.92em; font-weight: 700; color: var(--fg); background: var(--soft); border: 1px solid var(--line); border-radius: 8px; padding: 7px 11px; cursor: pointer; } .ox-bar button.on { background: var(--accent); border-color: var(--accent); color: #fff; }
.ox-sum { margin-right: auto; font-weight: 700; }
#pv-core.ox-only .cc-why, #pv-core.ox-only .cc > .cc-h, #pv-core.ox-only .cc > .table-wrap, #pv-core.ox-only .cc-rest, #pv-core.ox-only .sj > *:not(.cc):not(.cc-ch):not(h2), #pv-core.ox-only .ox-off { display: none; }
#pv-core.ox-redo .ox:not(.redo), #pv-core.ox-redo .cc:not(:has(.redo)), #pv-core.ox-redo .cc-ch, #pv-core.ox-redo .ox-again { display: none; }
@media (max-width: 520px) { .ox { grid-template-columns: 1fr; } .ox-b { justify-content: flex-end; } .ox-b button { width: 64px; } .ox-sum { flex: 1 0 100%; } }
.cc-ch { margin: 34px 0 10px; padding: 8px 14px; border-radius: 10px; background: var(--accent); color: #fff; font-weight: 800; font-size: 1.06em; line-height: 1.45; }
@media (prefers-color-scheme: dark) { .cc-ch { color: #1a1714; } }
.cc { margin: 26px 0 34px; }
.cc h3 { margin: 0 0 10px; font-size: 1.06em; line-height: 1.45; letter-spacing: -0.02em; padding-left: 11px; border-left: 4px solid var(--accent); }
.cc-why { background: var(--accent-soft); border-radius: 12px; padding: 12px 15px; margin: 0 0 12px; font-size: 0.96em; }
.cc-why::before { content: "💡 이해하기"; display: block; font-weight: 800; font-size: 0.88em; color: var(--accent); margin-bottom: 4px; }
.cc-flow::before { content: "🧭 이 장을 읽는 법"; }
.cc-why p { margin: 0 0 7px; } .cc-why p:last-child { margin-bottom: 0; }
.cc-key { width: 100%; border-collapse: collapse; margin-top: 8px; font-size: 0.96em; }
.cc-key th, .cc-key td { text-align: left; vertical-align: top; padding: 5px 8px 5px 0; border-top: 1px dashed var(--line); line-height: 1.55; }
.cc-key th { width: 31%; font-weight: 700; }
.cc-h { font-weight: 800; font-size: 0.88em; color: var(--accent); margin: 12px 0 6px; } .cc-h small { color: var(--muted); font-weight: 500; }
.cc-t > tbody > tr > th { width: 27%; font-size: 0.92em; line-height: 1.45; word-break: keep-all; }
.cc-t > tbody > tr > th.cc-in { padding-left: 20px; font-weight: 600; }
.tbl td.cc-g { background: var(--soft); font-weight: 700; font-size: 0.92em; padding: 6px 12px; }
.cc-l + .cc-l { margin-top: 3px; } .cc-l > b { display: inline-block; font-size: 0.8em; font-weight: 700; color: var(--accent); background: var(--accent-soft); border-radius: 5px; padding: 0 6px; margin-right: 6px; }
.cc-t:has(.cc-fig) > tbody > tr > th { width: 33%; }
.cc-fig { display: grid; gap: 5px; width: 100%; margin: 8px 0 2px; padding: 0; border: 0; background: none; cursor: zoom-in; }
.cc-fig img { display: block; width: 100%; max-width: 280px; height: auto; border-radius: 7px; }
@media (min-width: 521px) {
  .cc-t:has(.cc-fig) > tbody > tr > th { width: 36%; }
  .cc-fig:has(img + img) { grid-template-columns: 1fr 1fr; align-items: start; }
  .cc-fig:not(.cc-tall):has(img:nth-child(3):last-child) img:first-child { grid-column: 1 / -1; }
}
.cc-tip { margin-top: 4px; font-size: 0.88em; color: var(--muted); }
.cc-e + .cc-e { margin-top: 6px; } .cc-s { padding-left: 14px; color: var(--muted); } .cc-lb { color: var(--accent); margin-right: 4px; }
.cc-sw { display: inline-flex; align-items: center; gap: 7px; margin: 0 0 12px; font-size: 0.88em; font-weight: 700; cursor: pointer; }
.cc-fc { margin: 0 0 14px; font-size: 0.92em; font-weight: 700; } .cc-fc a { color: var(--accent); }
.cc-sw input { width: 17px; height: 17px; accent-color: var(--accent); }
#pv-core:has(#cc-min:checked) .cc-why { display: none; }
.cc-ex { margin-top: 10px; display: grid; gap: 8px; }
.ex-i { padding: 9px 12px 10px; border-radius: 10px; background: var(--soft); line-height: 1.65; }
.ex-m { display: flex; flex-wrap: wrap; align-items: center; gap: 4px 6px; margin-bottom: 4px; }
.ex-y, .ex-m i { padding: 0 8px; border-radius: 5px; font-size: 0.8em; font-weight: 700; font-style: normal; line-height: 1.75; }
.ex-y { background: color-mix(in srgb, var(--heart) 10%, var(--card)); color: var(--heart); } .ex-m i { background: var(--card); color: var(--muted); font-weight: 500; }
.ex-i:not(.open) .ex-q.long { display: -webkit-box; -webkit-box-orient: vertical; -webkit-line-clamp: 2; overflow: hidden; } .ex-q.long { cursor: pointer; } .hl-ink .ex-q.long { cursor: text; }
.ex-a { display: grid; grid-template-columns: auto 1fr; gap: 3px 8px; align-items: baseline; margin-top: 6px; padding-top: 6px; border-top: 1px solid var(--line); }
.ex-a em { padding: 0 7px; border-radius: 5px; background: var(--accent-soft); color: var(--accent); font-size: 0.8em; font-style: normal; font-weight: 700; line-height: 1.75; white-space: nowrap; }
.ex-s { font-weight: 700; } .ex-l { display: grid; gap: 4px; } .ex-a p { grid-column: 2; margin: 0; color: var(--muted); }
.cc-ex details[open] { display: grid; gap: 8px; } .cc-ex details .ex-i { margin-top: 8px; } .cc-ex summary { padding: 2px 4px; cursor: pointer; color: var(--accent); font-size: 0.88em; font-weight: 700; }
.ex-a em.ex-c { background: var(--card); color: var(--muted); } .ex-a em.ex-d { background: color-mix(in srgb, #2b8a3e 13%, var(--card)); color: #2b8a3e; } .ex-a strong { color: var(--accent); }
.ex-f { margin-top: 6px; } .ex-f .ex-q { margin-top: 4px; color: var(--muted); }
.ex-now { border: 1.5px solid color-mix(in srgb, var(--heart) 45%, var(--line)); background: var(--card); }
.ex-o { display: grid; gap: 1px; margin-top: 8px; border-top: 1px solid var(--line); padding-top: 4px; }
.ex-o > div { display: grid; grid-template-columns: 1.3em 1fr; gap: 0 6px; padding: 5px 8px; border-radius: 8px; } .ex-o > .hit { background: var(--accent-soft); font-weight: 600; }
.ex-o b { color: #2b8a3e; } .ex-o .x b { color: #e03131; } .ex-o p { margin: 1px 0 0; color: var(--muted); font-weight: 400; font-size: 0.94em; }
#pv-core:has(#cc-now:checked) :is(.cc:not(:has(.ex-now)), .cc-why, .cc-h, .ox-set, .ox-bar, .ox-off, .cc-t tr:not(:has(.ex-now)), .cc > .table-wrap:not(:has(.ex-now)), .cc-rest:not(:has(.ex-now)), .ex-more, .ex-i:not(.ex-now), .ex-h) { display: none; }
.cc-rest { margin: 0 0 14px; padding: 12px 14px 14px; border: 1px solid var(--line); border-radius: 12px; background: var(--card); font-size: 0.94em; } .ex-h { font-weight: 800; color: var(--accent); }
#pv-core:has(#cc-exon:not(:checked)) .cc-ex { display: none; } .cc-sw + .cc-sw { margin-left: 18px; }
@media (max-width: 520px) { .ex-i { padding: 8px 10px 9px; } .ex-a { display: block; } .ex-a > div { margin-bottom: 4px; } .ex-a em { float: left; margin: 2px 6px 0 0; } .cc-sw + .cc-sw { margin-left: 0; } .cc-key th, .cc-key td { display: block; width: auto; } .cc-key td { border-top: 0; padding-top: 0; } }
</style>'''
parts = [CSS, f'<h1 class="cb-title">{BOOK} 핵심 정리본</h1>',
         '<div class="cb-sub">① 마인드맵으로 흐름 잡기 → ② 소단원마다 💡 이해하기 → 📌 외울 것 → 🔎 기출 체크 → ✅ OX 순으로 읽기. ♥는 RC야마 강조, ⚠️는 실제 오답 선지다.' + ('' if a.book == 'obgyn' else ' 외울 것 아래 <b>♥ 21학번 기말 5번</b>처럼 적힌 줄이 실제 기출이다. <b>단서</b>(답을 정하는 말) → <b>답</b> → <b>구별</b>(헷갈리는 보기와 가르는 점)만 읽어도 된다.') + '</div>',
         '<nav class="cb-nav" aria-label="챕터 이동"><button type="button" class="cb-open" data-nav="open" aria-expanded="false">📑 챕터 이동<span class="cb-where"></span></button>'
         '<a href="#cb-map">한눈에 보기</a>' + ''.join(f'<a href="#{p[5]}">{p[4].split(" (")[0]}</a>' for p in SUBJ) +
         '<span class="cb-step"><button type="button" data-nav="prev" aria-label="이전 소단원">◀</button><button type="button" data-nav="next" aria-label="다음 소단원">▶</button></span>'
         f'<div class="toc" hidden>{"".join(tocs)}</div></nav>',
         '<label class="cc-sw"><input type="checkbox" id="cc-min"/>설명 숨기고 외울 것만 보기 (두 번째 볼 때)</label>'
         + ('' if a.book == 'obgyn' else '<label class="cc-sw"><input type="checkbox" id="cc-exon" checked/>♥ 기출 문제 같이 보기</label>')
         + (f'<label class="cc-sw"><input type="checkbox" id="cc-now"/>{FULL[a.book]} 기출만 모아 보기 ({sum(b.count("ex-i ex-now") for b in bodies)}문항, 보기별 풀이)</label>' if a.book in FULL else ''),
         f'<p class="cc-fc">{EXTRA}</p>',
         f'<div class="ox-bar"><span class="ox-sum">✅ OX <span data-ox="sum">0 / {ox_n}</span></span>'
         '<button type="button" data-ox="only">OX만 풀기</button><button type="button" data-ox="redo">틀린 문제만 다시</button><button type="button" data-ox="reset">기록 지우기</button></div>',
         '<h2 class="cb-h ox-off" id="cb-map">🗺️ 한눈에 보는 흐름</h2>', '<div class="ox-off">' + '\n'.join(mm) + '</div>']
for p, b in zip(SUBJ, bodies):
    parts += [f'<div class="sj {p[7]}"><h2 class="cb-h" id="{p[5]}">{p[4]} — 소단원별 이해 · 핵심 · 기출</h2>', b, '</div>']
html = '\n'.join(parts)


def chars(drop):
    d = BeautifulSoup(html, 'html.parser')
    for x in d.select(drop):
        x.decompose()
    return len(d.get_text())


# the hangul reading line repeats the hanja line above it, so it is not counted
DUP = 'style, .cc-ex, .cb-nav, .ox-set, .ox-bar, div[style*="dashed #ccc"]'
plain = chars(DUP)
mins, quick = plain // 550, chars(DUP + ', .cc-why') // 550

if a.book == 'obgyn':  # portal card
    link = ('<a class="subject-card" data-keywords="부인과 산과 핵심 정리본 마인드맵" data-status="ready" data-week="week1" href="./core_obgyn.html">'
            '<div class="card-top"><div class="card-top-left"><span class="card-idx">★</span><span class="slot-time">시험 직전</span></div>'
            '<span class="card-cat">🔒</span></div><h4 class="card-title">부인과 · 산과 핵심 정리본</h4>'
            '<div class="card-prof">마인드맵 + 소단원별 이해 · 핵심 · 기출</div>'
            f'<div class="card-badges"><span class="meta-badge">약 {mins}분 · 설명 숨기면 {quick}분</span><span class="meta-badge">OX {ox_n}문제</span></div>'
            '<div class="card-footer"><span>정리본 열기</span><span>→</span></div></a>')
else:  # bottom of the subject page: it has no core-book CSS, so the button is styled inline
    link = (f'<div class="card-body" style="text-align:center;padding:22px 16px;"><div style="font-weight:800;font-size:1.1em;">📖 {BOOK} 핵심 정리본</div>'
            f'<div style="margin:6px 0 14px;font-size:0.92em;line-height:1.6;opacity:0.8;">마인드맵 → 소단원마다 이해 · 외울 것 · 기출 · OX {ox_n}문제<br/>약 {mins}분 · 설명 숨기면 {quick}분</div>'
            f'<a href="./core_obgyn.html?b={a.book}" style="display:inline-block;padding:12px 26px;border-radius:999px;background:#d9480f;color:#fff;font-weight:800;text-decoration:none;">정리본 열기 →</a></div>')

if a.book in OPEN:
    json.dump({'html': html, 'title': f'{BOOK} 핵심 정리본'}, open(f'pv/core_{a.book}.json', 'w', encoding='utf-8', newline='\n'), ensure_ascii=False)
    for fn in (f'pv/core_{a.book}.bin', LINK_FILE):
        if os.path.exists(fn):
            os.remove(fn)
    s = open(SUBJ[0][1], encoding='utf-8', newline='').read()
    i, j = s.index('<!-- pv-sum:start -->'), s.index('<!-- pv-sum:end -->')
    s = s[:i] + '<!-- pv-sum:start -->\n<div id="pv-sum" style="margin-top:28px;border:1.5px solid #f59e0b;border-radius:14px;">' + link + '</div>\n' + s[j:]
    open(SUBJ[0][1], 'w', encoding='utf-8', newline='').write(s)
    FILES = []
else:
    FILES = [(f'pv/core_{a.book}.bin', {'html': html, 'title': f'{BOOK} 핵심 정리본'}), (LINK_FILE, {'html': link})]
key = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=b'kmed-pv-salt-v1!', iterations=200000).derive(pw.encode())
for fn, obj in FILES:
    iv = os.urandom(12)
    open(fn, 'wb').write(iv + AESGCM(key).encrypt(iv, json.dumps(obj, ensure_ascii=False).encode(), None))
print('core chars', plain, f'~{mins}분 / {quick}분', 'ox', ox_total, 'mindmap chars', len(re.sub(r'<[^>]+>', '', '\n'.join(mm))))
if a.plain:
    open(a.plain, 'w', encoding='utf-8').write(html)
