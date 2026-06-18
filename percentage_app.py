# -*- coding: utf-8 -*-
"""
초등 6학년 백분율 디지털 학습지 (Streamlit)
- 교수학습과정안(6-1-4, 06차시) 기반: 줄넘기 상황 → 백분율 뜻 → 비율을 백분율로 나타내기
- 페르소나: 수학을 어려워하는 학생 / 직관적·즉각적 보상 / 실생활 연결
실행: streamlit run percentage_app.py
"""
import streamlit as st

st.set_page_config(page_title="백분율 모험", page_icon="⭐", layout="centered")

# ----------------------------- 상태 초기화 -----------------------------
TOTAL_STARS = 9
if "stars" not in st.session_state:
    st.session_state.stars = set()          # 획득한 별 id 집합
if "grid" not in st.session_state:
    st.session_state.grid = [False] * 100   # 100칸 색칠 상태
if "converted" not in st.session_state:
    st.session_state.converted = False      # 미션1 변환 여부
if "cards" not in st.session_state:
    st.session_state.cards = [False, False, False, False]  # 카드 뒤집기
if "mul_done" not in st.session_state:
    st.session_state.mul_done = None        # 소수×100 계산 결과 표시 여부

def add_star(sid):
    st.session_state.stars.add(sid)

def has_star(sid):
    return sid in st.session_state.stars

# ----------------------------- 스타일 -----------------------------
st.markdown("""
<style>
.big-num { font-size: 26px; font-weight: 700; color: #185FA5; }
.concept-box { background:#F4F8FF; border:1px solid #D6E4F5; border-radius:12px; padding:16px 18px; }
.bar-bg { background:#EEF1F5; border-radius:6px; height:30px; overflow:hidden; }
.success-msg { color:#0F6E56; font-weight:600; }
.hint-msg { color:#8A6D1F; }
.stButton>button { border-radius:10px; }
</style>
""", unsafe_allow_html=True)

# ----------------------------- 진행도 헤더 -----------------------------
st.title("⭐ 백분율 대모험")
st.caption("오늘의 목표: 비율(분수·소수)을 백분율로 나타낼 수 있다!")

stars = len(st.session_state.stars)
st.progress(stars / TOTAL_STARS, text=f"백분율 마스터까지  {stars} / {TOTAL_STARS} ⭐")
st.markdown("<div style='font-size:20px; letter-spacing:2px; color:#EF9F27;'>"
            + "★" * stars + "☆" * (TOTAL_STARS - stars) + "</div>", unsafe_allow_html=True)
st.divider()

# ============================================================
# 미션 1 : 줄넘기 대결
# ============================================================
st.subheader("🏃 미션 1 · 줄넘기 대결! 누가 더 잘했을까?")
st.write("준기는 목표 **50분 중 40분**, 연수는 목표 **25분 중 21분** 줄넘기를 했어요. "
         "목표 시간이 서로 달라서 그냥은 비교가 안 돼요. "
         "둘 다 **목표 100분**이었다면 몇 분 한 셈일까요?")

def bar(label, value, max_value, color):
    pct = int(value / max_value * 100)
    st.markdown(
        f"<div style='display:flex;justify-content:space-between;font-size:13px;color:#555;'>"
        f"<span>{label}</span><span>{value} / {max_value}</span></div>"
        f"<div class='bar-bg'><div style='width:{pct}%;height:100%;background:{color};"
        f"color:#fff;font-size:12px;display:flex;align-items:center;justify-content:flex-end;"
        f"padding-right:8px;box-sizing:border-box;'>{value}</div></div>",
        unsafe_allow_html=True)

if not st.session_state.converted:
    bar("🐰 준기 (50분 중 40분)", 40, 50, "#378ADD")
    st.write("")
    bar("🐢 연수 (25분 중 21분)", 21, 25, "#D85A30")
    st.write("")
    if st.button("목표 100분으로 맞춰보기 ✨", type="primary"):
        st.session_state.converted = True
        add_star("m1")
        st.rerun()
    st.caption("버튼을 누르면 준기는 2배, 연수는 4배 해서 둘 다 100분 기준이 돼요.")
else:
    bar("🐰 준기 → 100분 중 80분", 80, 100, "#378ADD")
    st.write("")
    bar("🐢 연수 → 100분 중 84분", 84, 100, "#D85A30")
    st.success("이제 둘 다 100분 기준! 준기 **80%**, 연수 **84%** → **연수가 목표에 더 가깝게 했어요!** ⭐")

st.divider()

# ============================================================
# 미션 2 : 100칸 색칠
# ============================================================
st.subheader("🎨 미션 2 · 픽셀 아트로 그림 완성하기!")
st.markdown(
    "여기는 **100칸짜리 도화지**예요. 칸을 색칠하면 그림이 조금씩 완성돼요.  \n"
    "아래 **하트 모양**을 보고 똑같이 칠해볼까요? 💙")

st.markdown(
    "<div class='concept-box' style='line-height:1.9;'>"
    "🔎 <b>왜 칠한 칸이 바로 %일까요?</b><br>"
    "도화지 전체는 <b style='color:#185FA5;'>100칸</b> — 이게 바로 <b>기준량 100</b>이에요.<br>"
    "내가 칠한 칸은 <b>비교하는 양</b>이고요. 전체가 딱 100이니까, "
    "칠한 칸 수가 <b style='color:#185FA5;'>그대로 백분율(%)</b>이 돼요!<br>"
    "<span style='color:#555;'>예) 52칸 칠함 → 100칸 중 52칸 → <b>52%</b> 완성</span>"
    "</div>", unsafe_allow_html=True)

# 완성 목표 그림(하트) 패턴 — 10x10
HEART = [
    0,0,1,1,0,0,1,1,0,0,
    0,1,1,1,1,1,1,1,1,0,
    1,1,1,1,1,1,1,1,1,1,
    1,1,1,1,1,1,1,1,1,1,
    1,1,1,1,1,1,1,1,1,1,
    0,1,1,1,1,1,1,1,1,0,
    0,0,1,1,1,1,1,1,0,0,
    0,0,0,1,1,1,1,0,0,0,
    0,0,0,0,1,1,0,0,0,0,
    0,0,0,0,0,0,0,0,0,0,
]
heart_total = sum(HEART)  # 채워야 할 칸 수

# 미리보기(목표 그림)
preview = ""
for r in range(10):
    for c in range(10):
        preview += "💙" if HEART[r * 10 + c] else "⬜"
    preview += "<br>"
with st.expander(f"🎯 목표 그림 보기 (하트는 {heart_total}칸 = {heart_total}%)"):
    st.markdown(f"<div style='font-size:16px; line-height:1.1; letter-spacing:1px;'>{preview}</div>",
                unsafe_allow_html=True)

c1, c2, c3 = st.columns(3)
if c1.button("하트 자동 완성 💙"):
    st.session_state.grid = [bool(v) for v in HEART]; st.rerun()
if c2.button("반만 칠하기"):
    half = [False] * 100
    cnt = 0
    for i in range(100):
        if HEART[i] and cnt < heart_total // 2:
            half[i] = True; cnt += 1
    st.session_state.grid = half; st.rerun()
if c3.button("지우기"):
    st.session_state.grid = [False] * 100; st.rerun()

# 10x10 클릭 가능한 도화지
for r in range(10):
    cols = st.columns(10, gap="small")
    for c in range(10):
        idx = r * 10 + c
        on = st.session_state.grid[idx]
        label = "💙" if on else "⬜"
        if cols[c].button(label, key=f"cell_{idx}"):
            st.session_state.grid[idx] = not on
            st.rerun()

filled = sum(st.session_state.grid)
empty = 100 - filled
st.markdown(f"그림 완성도: <span class='big-num'>{filled}</span>칸 = "
            f"<span class='big-num'>{filled}%</span>", unsafe_allow_html=True)
st.caption(f"칠한 칸 {filled}% + 빈 칸 {empty}% = 100%  ·  도화지 전체는 항상 100%예요!")

# 목표 하트와 정확히 일치하는지 확인
matched = [bool(st.session_state.grid[i]) == bool(HEART[i]) for i in range(100)]
if filled >= 30:
    add_star("m2")
    if all(matched):
        st.success(f"와! 하트를 완성했어요 💙 **{filled}칸 = {filled}%** — 색칠한 칸이 그대로 퍼센트! ⭐")
    else:
        st.success(f"좋아요! **{filled}칸 = {filled}%**. 색칠한 칸이 그대로 퍼센트예요! ⭐")
else:
    st.caption(f"30칸 넘게 색칠해서 별을 받아보세요! 지금 {filled}% 완성 (목표 하트는 {heart_total}%)")

st.divider()

# ============================================================
# 개념 정리
# ============================================================
st.subheader("💡 개념 · 백분율이란?")
st.markdown("""
<div class='concept-box'>
<b>백분율</b> = 기준량을 <b style='color:#185FA5;'>100</b>으로 봤을 때의 비율. 기호는 <b>%</b>!<br>
아래 셋은 모두 <b>같은 양</b>이에요. 100으로 맞추니 비교가 쉽죠!
</div>
""", unsafe_allow_html=True)
st.latex(r"\frac{40}{50}\;=\;0.8\;=\;80\%")

st.divider()

# ============================================================
# 미션 3 : 분수·소수 → 백분율  (탭 3개: 방법 / 도움말 / 연습)
# ============================================================
st.subheader("🔁 미션 3 · 분수·소수를 백분율로 바꾸기")
st.write("먼저 「분수·소수가 뭐였지?」로 개념을 떠올리고, "
         "「바꾸는 방법」을 읽은 다음 「연습 문제」에 도전해 봐요!")

tab_basic, tab_way, tab_quiz = st.tabs(["🧩 분수·소수가 뭐였지?", "📘 바꾸는 방법", "✏️ 연습 문제"])

# ---------- 탭 1: 분수·소수 개념 ----------
with tab_basic:
    st.markdown("##### 🍕 분수 — 전체를 똑같이 나눈 것 중 몇 개")
    st.markdown(
        "전체를 똑같이 **5조각**으로 나누고 그중 **3조각**이면 이렇게 써요.  \n"
        "아래 숫자(분모)는 **몇 조각으로 나눴는지**, 위 숫자(분자)는 **그중 몇 개인지**를 나타내요.")
    cfa, cfb = st.columns(2)
    with cfa:
        st.latex(r"\frac{3}{5}")
        st.caption("5조각 중 3조각")
    with cfb:
        st.latex(r"\frac{40}{50}")
        st.caption("50조각 중 40조각")

    st.markdown("##### 🔢 소수 — 1보다 작은 부분을 점(.)으로 나타낸 것")
    st.markdown(
        "1을 다 채우지 못한 부분을 점 뒤에 적어요. 1을 똑같이 10칸으로 나눴을 때  \n"
        "8칸이면 **0.8**, 5칸이면 **0.5** 처럼요.")
    st.markdown(
        "<div class='concept-box' style='line-height:2;'>"
        "<b style='color:#185FA5;'>0.8</b> = 10칸 중 8칸 &nbsp;·&nbsp; "
        "<b style='color:#185FA5;'>0.5</b> = 10칸 중 5칸 (반쪽!)"
        "</div>", unsafe_allow_html=True)

    st.info("👉 분수도 소수도 **\"전체 중 얼마인지\"**를 나타내는 같은 친구예요. "
            "이걸 100 기준으로 바꾼 게 바로 **백분율(%)** 이고요!")

# ---------- 탭 2: 바꾸는 방법 ----------
with tab_way:
    st.markdown("##### 방법 ① 소수 → 백분율 (제일 쉬워요!)")
    st.markdown(
        "소수에 **100을 곱하고 % 붙이기**, 끝!  \n"
        "소수점을 **오른쪽으로 두 칸** 옮긴다고 생각하면 쉬워요.")
    a, b, c = st.columns(3)
    a.info("0.**8** → 0.80 → **80%**")
    b.info("0.**45** → **45%**")
    c.info("0.**07** → **7%**")

    st.markdown("**🧮 직접 100을 곱해보기** — 소수를 골라 버튼을 눌러보세요.")
    dval = st.radio("소수 고르기", [0.8, 0.45, 0.07, 0.5],
                    horizontal=True, label_visibility="collapsed", key="mul_dec")
    if st.button("× 100 계산하기", key="mul_btn"):
        st.session_state["mul_done"] = dval
    if st.session_state.get("mul_done") is not None:
        d = st.session_state["mul_done"]
        res = d * 100
        res_txt = f"{res:.0f}" if float(res).is_integer() else f"{res:g}"
        st.markdown(
            f"<div class='concept-box' style='font-size:17px; line-height:2;'>"
            f"<b style='color:#185FA5;'>{d:g}</b> × <b>100</b> = "
            f"<b style='color:#185FA5;'>{res_txt}</b><br>"
            f"그래서 <b style='color:#185FA5;'>{d:g} = {res_txt}%</b> 예요! "
            f"<span style='color:#555;'>(소수점이 오른쪽으로 두 칸 이동했죠?)</span>"
            f"</div>", unsafe_allow_html=True)

    st.markdown("##### 방법 ② 분수 → 백분율")
    st.markdown("분모를 **100으로 만들기**가 핵심! 분모가 100이 되면 분자가 바로 %예요.")
    st.latex(r"\frac{40}{50}\xrightarrow{\times 2}\frac{80}{100}=80\%")
    st.latex(r"\frac{3}{5}\xrightarrow{\times 20}\frac{60}{100}=60\%")
    st.latex(r"\frac{21}{25}\xrightarrow{\times 4}\frac{84}{100}=84\%")
    st.caption("💡 분모를 100으로 만들 때는 위(분자)와 아래(분모)에 똑같은 수를 곱해요.")

# ---------- 탭 3: 연습 문제 ----------
with tab_quiz:
    st.markdown("**Q1. 다음 분수는 몇 %일까요?**")
    st.latex(r"\frac{3}{5}")
    q1 = st.radio("Q1", ["35%", "60%", "50%", "65%"], index=None,
                  horizontal=True, label_visibility="collapsed", key="q1")
    if q1 == "60%":
        add_star("q1"); st.success("정답이에요! 분모 5를 20배 하면 100, 분자 3도 20배 → 60% ⭐")
    elif q1 is not None:
        st.markdown("<span class='hint-msg'>힌트: 분모 5를 100으로 만들려면 20배! 분자 3도 20배 → 60. 다시 골라봐요!</span>",
                    unsafe_allow_html=True)
    else:
        st.caption("힌트: 분모 5를 100으로 만들려면 20배! 그럼 분자 3도 20배.")

    st.write("")

    st.markdown("**Q2. 소수 0.45 는 몇 %일까요?**")
    q2 = st.radio("Q2", ["4.5%", "450%", "45%", "0.45%"], index=None,
                  horizontal=True, label_visibility="collapsed", key="q2")
    if q2 == "45%":
        add_star("q2"); st.success("정답이에요! 소수점을 오른쪽으로 두 칸! 0.45 → 45% ⭐")
    elif q2 is not None:
        st.markdown("<span class='hint-msg'>힌트: 소수점을 오른쪽으로 두 칸 옮겨요. 0.45 → 45. 다시 골라봐요!</span>",
                    unsafe_allow_html=True)
    else:
        st.caption("힌트: 소수점을 오른쪽으로 두 칸! 0.45 → 45.")

st.divider()

# ============================================================
# 미션 4 : 실생활 카드
# ============================================================
st.subheader("🔎 미션 4 · 백분율은 우리 주변에 가득!")
st.write("카드를 눌러보세요. 생활 속 어디에 %가 숨어 있는지 찾아봐요. (모두 뒤집으면 별 획득!)")

card_data = [
    ("🛍️", "30% 할인", "10000원짜리가 3000원 싸져요"),
    ("🔋", "배터리 85%", "100칸 중 85칸 남았다는 뜻"),
    ("🌧️", "비 올 확률 60%", "100번 중 60번은 비가 와요"),
    ("🧃", "과즙 100%", "전부 다 과일즙이라는 뜻"),
]

cc = st.columns(2)
for i, (face, title, body) in enumerate(card_data):
    col = cc[i % 2]
    if st.session_state.cards[i]:
        col.markdown(
            f"<div class='concept-box' style='text-align:center;min-height:96px;'>"
            f"<div style='font-weight:700;color:#185FA5;'>{title}</div>"
            f"<div style='font-size:13px;color:#555;margin-top:6px;'>{body}</div></div>",
            unsafe_allow_html=True)
    else:
        if col.button(f"{face}\n\n눌러보기", key=f"card_{i}"):
            st.session_state.cards[i] = True
            st.rerun()

if all(st.session_state.cards):
    add_star("m4")
    st.success("백분율이 이렇게 자주 쓰여요! 다 찾았어요 ⭐")
else:
    st.caption("카드를 모두 뒤집어 보세요!")

st.divider()

# ============================================================
# 미션 5 : 성취 평가 (정의 / 넓이 비율 / 구하는 방법)
# ============================================================
st.subheader("🏅 미션 5 · 마지막 성취 평가")
st.write("배운 내용을 확인해 봐요. 세 문제를 모두 맞히면 별 3개를 한 번에 받아요!")

# 평가 1 — 백분율의 정의
st.markdown("**평가 1. 백분율의 뜻으로 알맞은 것은?**")
e1 = st.radio(
    "e1",
    ["기준량을 1로 봤을 때의 비율",
     "기준량을 100으로 봤을 때의 비율",
     "두 수를 더한 값",
     "비교하는 양에서 기준량을 뺀 값"],
    index=None, label_visibility="collapsed", key="eval1")
if e1 == "기준량을 100으로 봤을 때의 비율":
    add_star("e1"); st.success("정답! 백분율은 기준량을 100으로 봤을 때의 비율이에요. 기호는 % ⭐")
elif e1 is not None:
    st.markdown("<span class='hint-msg'>다시 생각해 봐요. '백(百)'은 100을 뜻해요. 무엇을 100으로 봤을까요?</span>",
                unsafe_allow_html=True)

st.write("")

# 평가 2 — 화단/텃밭 넓이 비율
st.markdown("**평가 2. 화단의 넓이는 14㎡, 텃밭의 넓이는 25㎡ 입니다. "
            "화단의 넓이는 텃밭의 넓이의 몇 %일까요?**")
st.caption("힌트: (화단 ÷ 텃밭) × 100. 텃밭(기준량) 25를 100으로 만들려면 4배!")
with st.expander("🆘 풀이 과정이 궁금하면 눌러보세요"):
    st.markdown(
        "① 기준량은 **텃밭 25㎡**, 비교하는 양은 **화단 14㎡**  \n"
        "② 비율을 분수로 나타내고, 분모 25를 100으로 만들어요(4배):")
    st.latex(r"\frac{14}{25}\xrightarrow{\times 4}\frac{56}{100}=56\%")
    st.caption("또는 14 ÷ 25 = 0.56 → × 100 = 56%")
e2 = st.radio("e2", ["39%", "56%", "44%", "64%"], index=None,
              horizontal=True, label_visibility="collapsed", key="eval2")
if e2 == "56%":
    add_star("e2"); st.success("정답! 14를 25로 나누면 0.56, ×100 하면 56% ⭐")
elif e2 is not None:
    st.markdown("<span class='hint-msg'>아쉬워요. 25를 4배 하면 100, 그럼 14도 4배 해야 해요. 다시!</span>",
                unsafe_allow_html=True)

st.write("")

# 평가 3 — 백분율 구하는 방법
st.markdown("**평가 3. 비율을 백분율로 바르게 구한 것은?**")
e3 = st.radio(
    "e3",
    ["소수 0.3 → 3%",
     "20분의 7 → (7÷20)×100 = 35%",
     "4분의 1 → 14%",
     "소수 0.6 → 0.6%"],
    index=None, label_visibility="collapsed", key="eval3")
if e3 == "20분의 7 → (7÷20)×100 = 35%":
    add_star("e3"); st.success("정답! 비율에 100을 곱하면 백분율. 7÷20=0.35 → ×100 = 35% ⭐")
elif e3 is not None:
    st.markdown("<span class='hint-msg'>비율에는 꼭 100을 곱해야 해요. 0.3은 30%, 4분의 1은 25%, 0.6은 60%랍니다.</span>",
                unsafe_allow_html=True)

# ============================================================
# 피날레
# ============================================================
if len(st.session_state.stars) >= TOTAL_STARS:
    st.divider()
    st.balloons()
    st.success("🏆 **별 9개 완성! 백분율 마스터!**\n\n"
               "백분율의 뜻을 알고, 분수·소수를 백분율로 바꾸고, 넓이까지 비교했어요. "
               "이제 무엇이든 100으로 맞춰 비교할 수 있어요!")

# 다시하기
st.divider()
if st.button("처음부터 다시하기 🔄"):
    for k in ["stars", "grid", "converted", "cards", "mul_done", "q1", "q2",
              "mul_dec", "eval1", "eval2", "eval3"]:
        if k in st.session_state:
            del st.session_state[k]
    st.rerun()
