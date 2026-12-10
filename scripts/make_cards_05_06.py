"""카드뉴스 #5(목 통증), #6(허리 디스크) SVG 생성 스크립트.
#4와 같은 1080x1350 양식. 실행: python3 scripts/make_cards_05_06.py
"""
import os
from xml.sax.saxutils import escape as esc

NAVY, TEAL, MINT, MINT2, GRAY, LINE, SOFT = "#1E3A5F", "#14B8A6", "#F0FDFA", "#CCFBF1", "#64748B", "#E2E8F0", "#F8FAFC"
FONT = "Pretendard, 'Noto Sans KR', 'Noto Sans CJK KR', 'Apple SD Gothic Neo', 'Malgun Gothic', sans-serif"


def head():
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1350" viewBox="0 0 1080 1350" font-family="{FONT}">\n'
            f'<rect width="1080" height="1350" fill="#FFFFFF" />\n')


def foot(series_label, page, total):
    return (f'<line x1="80" y1="1220" x2="1000" y2="1220" stroke="{LINE}" stroke-width="2" />\n'
            f'<text x="80" y="1275" font-size="26" font-weight="600" fill="{GRAY}">{esc(series_label)}</text>\n'
            f'<text x="1000" y="1275" text-anchor="end" font-size="26" font-weight="700" fill="{NAVY}">{page}/{total}</text>\n</svg>\n')


def lines(x, y, size, weight, fill, rows, gap):
    out = f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" letter-spacing="-1">\n'
    for i, r in enumerate(rows):
        out += f'<tspan x="{x}" dy="{0 if i == 0 else gap}">{esc(r)}</tspan>\n'
    return out + '</text>\n'


def title_bar(text):
    return (f'<rect x="0" y="0" width="1080" height="18" fill="{NAVY}" />\n'
            f'<rect x="80" y="95" width="72" height="8" rx="4" fill="{TEAL}" />\n'
            f'<text x="80" y="175" font-size="56" font-weight="800" fill="{NAVY}" letter-spacing="-1.5">{esc(text)}</text>\n')


def cover(title_rows, sub_rows, label, total):
    s = head()
    s += f'<rect x="0" y="0" width="1080" height="24" fill="{NAVY}" />\n'
    s += f'<rect x="80" y="130" width="120" height="10" rx="5" fill="{TEAL}" />\n'
    s += f'<circle cx="900" cy="240" r="140" fill="{MINT}" />\n<circle cx="900" cy="240" r="85" fill="{MINT2}" opacity="0.7" />\n'
    s += f'<rect x="886" y="190" width="28" height="100" rx="6" fill="{TEAL}" opacity="0.8" />\n<rect x="850" y="226" width="100" height="28" rx="6" fill="{TEAL}" opacity="0.8" />\n'
    s += lines(80, 390, 88, 800, NAVY, title_rows, 125)
    s += f'<line x1="80" y1="740" x2="1000" y2="740" stroke="{LINE}" stroke-width="3" />\n<line x1="80" y1="740" x2="260" y2="740" stroke="{TEAL}" stroke-width="6" />\n'
    s += f'<rect x="80" y="810" width="920" height="210" rx="24" fill="{SOFT}" stroke="{LINE}" stroke-width="2" />\n<rect x="80" y="810" width="16" height="210" rx="8" fill="{TEAL}" />\n'
    s += lines(140, 902, 44, 700, NAVY, sub_rows, 64)
    return s + foot(label, 1, total)


def ci_chart(y, lo, est, hi, lo_lbl, hi_lbl, xmin=-1.0, xmax=0.6, note_left="", note_right=""):
    """신뢰구간 막대. 0선을 점선으로 표시."""
    x0, x1 = 160, 920

    def X(v):
        return x0 + (v - xmin) / (xmax - xmin) * (x1 - x0)
    s = f'<rect x="130" y="{y}" width="820" height="210" rx="18" fill="#FFFFFF" stroke="{LINE}" stroke-width="2" />\n'
    zx = X(0)
    s += f'<line x1="{zx:.0f}" y1="{y + 20}" x2="{zx:.0f}" y2="{y + 160}" stroke="{TEAL}" stroke-width="4" stroke-dasharray="8,6" />\n'
    s += f'<text x="{zx:.0f}" y="{y + 190}" text-anchor="middle" font-size="24" font-weight="800" fill="{TEAL}">0</text>\n'
    cy = y + 90
    s += f'<line x1="{X(lo):.0f}" y1="{cy}" x2="{X(hi):.0f}" y2="{cy}" stroke="{NAVY}" stroke-width="10" stroke-linecap="round" />\n'
    for v in (lo, hi):
        s += f'<line x1="{X(v):.0f}" y1="{cy - 17}" x2="{X(v):.0f}" y2="{cy + 17}" stroke="{NAVY}" stroke-width="6" />\n'
    s += f'<circle cx="{X(est):.0f}" cy="{cy}" r="18" fill="{TEAL}" stroke="{NAVY}" stroke-width="5" />\n'
    if note_left:
        s += f'<text x="160" y="{y + 190}" font-size="22" font-weight="600" fill="{GRAY}">{esc(note_left)}</text>\n'
    if note_right:
        s += f'<text x="920" y="{y + 190}" text-anchor="end" font-size="22" font-weight="600" fill="{GRAY}">{esc(note_right)}</text>\n'
    return s


def pill(y, text):
    return (f'<rect x="80" y="{y}" width="920" height="125" rx="22" fill="{MINT}" stroke="{TEAL}" stroke-width="2.5" />\n'
            f'<circle cx="145" cy="{y + 62}" r="14" fill="{TEAL}" />\n'
            f'<text x="185" y="{y + 76}" font-size="38" font-weight="700" fill="{NAVY}">{esc(text)}</text>\n')


def dark_box(y, rows, h=235):
    s = f'<rect x="80" y="{y}" width="920" height="{h}" rx="24" fill="{NAVY}" />\n'
    s += f'<rect x="115" y="{y + 40}" width="12" height="{h - 80}" rx="6" fill="{TEAL}" />\n'
    return s + lines(155, y + 105, 38, 700, "#FFFFFF", rows, 58)


def bullet_list(y, items, gap=118, size=38):
    s = ''
    for i, (head_t, sub) in enumerate(items):
        yy = y + i * gap
        s += f'<rect x="80" y="{yy}" width="920" height="{gap - 18}" rx="20" fill="{SOFT}" stroke="{LINE}" stroke-width="2" />\n'
        s += f'<circle cx="138" cy="{yy + (gap - 18) / 2:.0f}" r="24" fill="{TEAL}" />\n'
        s += f'<text x="138" y="{yy + (gap - 18) / 2 + 10:.0f}" text-anchor="middle" font-size="26" font-weight="800" fill="#FFFFFF">{i + 1}</text>\n'
        s += f'<text x="190" y="{yy + 48}" font-size="{size}" font-weight="800" fill="{NAVY}">{esc(head_t)}</text>\n'
        if sub:
            s += f'<text x="190" y="{yy + 86}" font-size="27" font-weight="500" fill="{GRAY}">{esc(sub)}</text>\n'
    return s


def write(folder, pages):
    os.makedirs(folder, exist_ok=True)
    for i, svg in enumerate(pages, 1):
        with open(os.path.join(folder, f"{i:02d}.svg"), "w", encoding="utf-8") as f:
            f.write(svg)


# ---------------- #5 목 통증 ----------------
L5 = "부위별 근거 허브 · 근거로 보는 재활 #5"
T5 = 7
p5 = []
p5.append(cover(["목 통증,", "스트레칭만으로", "충분할까?"], ["Cochrane 리뷰 · RCT · JOSPT 지침으로", "본 목 운동의 근거"], L5, T5))

s = head() + title_bar("스트레칭만 했을 때")
s += f'<rect x="80" y="245" width="920" height="420" rx="28" fill="{SOFT}" stroke="{LINE}" stroke-width="2" />\n'
s += lines(130, 340, 40, 800, NAVY, ["목·어깨·어깨뼈 부위에", "스트레칭이나 지구력 운동만 하면"], 56)
s += lines(130, 500, 52, 800, TEAL, ["통증·기능 효과가", "미미했어요"], 70)
s += pill(705, "Cochrane 리뷰 27편 · 2,485명 (2015)")
s += dark_box(870, ["‘늘리기’만으로는 부족하고,", "근력운동을 함께 해야 해요"])
p5.append(s + foot(L5, 2, T5))

s = head() + title_bar("근력 + 스트레칭을 함께 하면")
s += f'<rect x="80" y="245" width="920" height="470" rx="28" fill="{SOFT}" stroke="{LINE}" stroke-width="2" />\n'
s += lines(130, 330, 40, 800, NAVY, ["치료 직후 통증 SMD −0.35", "(95% CI −0.60 ~ −0.10)"], 54)
s += ci_chart(455, -0.60, -0.35, -0.10, "", "", note_left="← 통증 감소", note_right="통증 증가 →")
s += pill(750, "Cochrane 2012 · 만성 목 통증 · 복합 운동")
s += dark_box(915, ["신뢰구간이 0을 넘지 않음 →", "효과가 있어요 (근거 수준: 중등도)"])
p5.append(s + foot(L5, 3, T5))

s = head() + title_bar("1년 근력운동 RCT")
s += f'<rect x="80" y="245" width="920" height="300" rx="28" fill="{SOFT}" stroke="{LINE}" stroke-width="2" />\n'
s += lines(130, 335, 40, 800, NAVY, ["만성 목 통증 여성 사무직 180명", "12개월 근력·지구력 훈련"], 56)
s += lines(130, 480, 34, 600, GRAY, ["Ylinen J, et al. JAMA 2003"], 50)
s += bullet_list(585, [("근력 훈련군: 통증·장애 감소", "고무밴드 등척성 근력 운동"),
                       ("지구력 훈련군: 통증·장애 감소", "가벼운 반복 운동"),
                       ("스트레칭·유산소만: 덜 효과적", "대조군도 스트레칭과 유산소는 했음")], gap=150, size=36)
p5.append(s + foot(L5, 4, T5))

s = head() + title_bar("지침은 뭐라고 할까?")
s += pill(230, "JOSPT 목 통증 임상진료지침 (2017)")
s += bullet_list(395, [("급성 + 가동성 결손 (B)", "목 가동범위 운동, 견갑흉곽·팔 근력 운동"),
                       ("만성 + 가동성 결손 (B)", "경부·견갑흉곽 복합 운동 + 도수치료"),
                       ("만성 + 운동 협응 손상 (C)", "개별화된 점진적 근력·지구력·협응 운동")], gap=160, size=36)
s += dark_box(895, ["운동은 ‘복합’으로,", "도수치료는 운동과 묶어서"], h=220)
p5.append(s + foot(L5, 5, T5))

s = head() + title_bar("매일 5분 루틴")
s += bullet_list(230, [("목 천천히 움직이기 · 30초", "아프지 않은 범위에서 돌리고 기울이기"),
                       ("누워서 턱 당기기 · 1분 30초", "머리는 바닥에 붙인 채 작은 끄덕임 10초×10"),
                       ("위등세모근 스트레칭 · 1분", "의자 잡은 손 반대쪽으로 기울여 30초"),
                       ("등 펴기 · 1분", "등받이 위로 윗등만, 고개는 젖히지 않기"),
                       ("어깨뼈 모으기 · 1분", "어깨 으쓱 없이 5초 유지 ×10, 2세트")], gap=180, size=36)
p5.append(s + foot(L5, 6, T5))

s = head() + title_bar("알아둘 점")
s += f'<rect x="80" y="245" width="920" height="300" rx="28" fill="{SOFT}" stroke="{LINE}" stroke-width="2" />\n'
s += lines(130, 335, 38, 800, NAVY, ["목 운동 연구는 아직 고품질 근거가", "없어 효과에 불확실성이 있어요"], 56)
s += lines(130, 480, 30, 600, GRAY, ["개인차가 있고, 꾸준히 몇 주~몇 달 해야 해요"], 46)
s += dark_box(585, ["이럴 땐 진료가 먼저", "팔 저림·힘 빠짐 · 외상 후 통증", "열·체중 감소 · 심한 두통·어지럼"], h=300)
s += lines(80, 990, 26, 600, GRAY, ["근거: Kay 2012 · Gross 2015 (Cochrane CD004250) · Ylinen 2003", "JOSPT Neck Pain CPG 2017 · Blomgren 2018 (BMC MSD)",
                                    "이 카드는 교육용 요약이며 개인 진단·치료를 대신하지 않습니다."], 44)
p5.append(s + foot(L5, 7, T5))

write("cards/05", p5)

# ---------------- #6 허리 디스크 ----------------
L6 = "부위별 근거 허브 · 근거로 보는 재활 #6"
T6 = 7
p6 = []
p6.append(cover(["허리 디스크,", "누워서", "쉬어야 할까?"], ["Cochrane 리뷰 · 메타분석 · NICE 지침으로", "본 디스크 생활 수칙"], L6, T6))

s = head() + title_bar("침상 안정 vs 활동 유지")
s += f'<rect x="80" y="245" width="920" height="470" rx="28" fill="{SOFT}" stroke="{LINE}" stroke-width="2" />\n'
s += lines(130, 330, 40, 800, NAVY, ["좌골신경통 · 통증 SMD −0.03", "(95% CI −0.24 ~ 0.18)"], 54)
s += ci_chart(455, -0.24, -0.03, 0.18, "", "", xmin=-0.6, xmax=0.6, note_left="← 침상 안정 유리", note_right="활동 유지 유리 →")
s += pill(750, "Cochrane 리뷰 (Dahm 2010) · 중등도 근거")
s += dark_box(915, ["누워 쉬어도 더 낫지 않아요", "기능도 차이 거의 없음 (SMD 0.19)"])
p6.append(s + foot(L6, 2, T6))

s = head() + title_bar("디스크는 저절로 줄기도 해요")
s += f'<rect x="80" y="245" width="920" height="420" rx="28" fill="{SOFT}" stroke="{LINE}" stroke-width="2" />\n'
s += lines(130, 345, 40, 800, NAVY, ["비수술 치료 후 튀어나온 디스크가", "흡수된 비율"], 56)
s += f'<text x="130" y="590" font-size="150" font-weight="800" fill="{TEAL}" letter-spacing="-4">66.7%</text>\n'
s += f'<text x="620" y="585" font-size="36" font-weight="700" fill="{NAVY}">약 3명 중 2명</text>\n'
s += pill(705, "메타분석 (Zhong 2017, Pain Physician)")
s += dark_box(870, ["다만 MRI에서 줄어든 정도와", "통증 회복이 꼭 일치하진 않아요"])
p6.append(s + foot(L6, 3, T6))

s = head() + title_bar("유형마다 다른 흡수 확률")
rows = [("팽윤 (bulging)", 13.3), ("돌출 (protrusion)", 52.5), ("탈출 (extrusion)", 70.4), ("격리 (sequestration)", 93.0)]
for i, (lbl, v) in enumerate(rows):
    yy = 260 + i * 170
    s += f'<text x="80" y="{yy + 40}" font-size="36" font-weight="800" fill="{NAVY}">{esc(lbl)}</text>\n'
    s += f'<rect x="80" y="{yy + 65}" width="920" height="56" rx="14" fill="{SOFT}" stroke="{LINE}" stroke-width="2" />\n'
    s += f'<rect x="80" y="{yy + 65}" width="{920 * v / 100:.0f}" height="56" rx="14" fill="{TEAL}" />\n'
    tx = 80 + 920 * v / 100
    if v > 25:
        s += f'<text x="{tx - 18:.0f}" y="{yy + 104}" text-anchor="end" font-size="32" font-weight="800" fill="#FFFFFF">{v}%</text>\n'
    else:
        s += f'<text x="{tx + 18:.0f}" y="{yy + 104}" font-size="32" font-weight="800" fill="{NAVY}">{v}%</text>\n'
s += dark_box(950, ["많이 튀어나온 유형일수록", "오히려 잘 흡수되는 경향"], h=220)
s += lines(80, 1200, 22, 600, GRAY, ["J Neurosurg Spine 2023 메타분석"], 30)
p6.append(s + foot(L6, 4, T6))

s = head() + title_bar("‘앉으면 디스크 압력 최고’?")
s += f'<rect x="80" y="245" width="920" height="360" rx="28" fill="{SOFT}" stroke="{LINE}" stroke-width="2" />\n'
s += lines(130, 335, 38, 800, NAVY, ["1960년대 연구에서 나온 통념", "1999년 생체 내 측정에서는"], 56)
s += lines(130, 490, 38, 800, TEAL, ["앉기가 서기보다 부하가 높다는", "결과가 확인되지 않았어요"], 56)
s += pill(645, "Wilke 1999 (Spine) 디스크 내압 측정")
s += dark_box(810, ["문제는 ‘앉기’ 자체보다", "오래 같은 자세로 있는 것", "30~40분마다 자세 바꾸기"], h=300)
p6.append(s + foot(L6, 5, T6))

s = head() + title_bar("NICE 지침 (NG59)")
s += bullet_list(230, [("평소 활동을 이어가도록 격려", "누워 있기보다 움직이기"),
                       ("운동 프로그램 고려", "근력·유산소·심신 운동, 개인에 맞게"),
                       ("벨트·코르셋은 제공하지 않음", "근육이 지지대가 되어야"),
                       ("영상검사는 일상적으로 하지 않음", "1차 진료 단계에서")], gap=190, size=36)
s += lines(80, 1060, 26, 600, GRAY, ["NICE. Low back pain and sciatica in over 16s (2016, 2020 개정)"], 40)
p6.append(s + foot(L6, 6, T6))

s = head() + title_bar("바로 병원에 가야 할 신호")
s += dark_box(245, ["소변·대변 조절 이상", "안장 부위(엉덩이·항문 주변) 감각 저하", "다리 힘이 점점 빠짐 · 발끝 들기 어려움", "열 · 체중 감소 · 암 병력"], h=380)
s += lines(130, 735, 34, 700, NAVY, ["마미증후군 등 응급일 수 있어요"], 50)
s += lines(80, 880, 26, 600, GRAY, ["근거: Dahm 2010 (Cochrane CD007612) · Zhong 2017 (Pain Physician)", "J Neurosurg Spine 2023 · Wilke 1999 (Spine) · NICE NG59",
                                    "이 카드는 교육용 요약이며 개인 진단·치료를 대신하지 않습니다."], 44)
p6.append(s + foot(L6, 7, T6))

write("cards/06", p6)
print("ok")
