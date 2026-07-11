import streamlit as st
from datetime import datetime
import calendar

st.title("⏳ Your Life in Numbers")

# ---------- Dropdowns ----------
years = list(range(1920, datetime.now().year + 1))
months = list(range(1, 13))

col1, col2, col3 = st.columns(3)

with col1:
    birth_year = st.selectbox("Year", years, index=len(years) - 20)

with col2:
    birth_month = st.selectbox("Month", months)

with col3:
    days_in_month = calendar.monthrange(birth_year, birth_month)[1]
    birth_day = st.selectbox("Date", list(range(1, days_in_month + 1)))

birth_date = datetime(birth_year, birth_month, birth_day)
now = datetime.now()

# ---------- Age ----------
age = now.year - birth_date.year
if (now.month, now.day) < (birth_date.month, birth_date.day):
    age -= 1

# ---------- Days until next birthday ----------
try:
    next_birthday = datetime(now.year, birth_date.month, birth_date.day)
except ValueError:
    next_birthday = datetime(now.year, birth_date.month, 28)

if next_birthday < now:
    try:
        next_birthday = datetime(now.year + 1, birth_date.month, birth_date.day)
    except ValueError:
        next_birthday = datetime(now.year + 1, birth_date.month, 28)

days_until_birthday = (next_birthday - now).days

# ---------- Zodiac ----------
def get_zodiac(month, day):
    zodiac_dates = [
        (1, 20, "Capricorn"), (2, 19, "Aquarius"), (3, 20, "Pisces"),
        (4, 20, "Aries"), (5, 21, "Taurus"), (6, 21, "Gemini"),
        (7, 22, "Cancer"), (8, 23, "Leo"), (9, 23, "Virgo"),
        (10, 23, "Libra"), (11, 22, "Scorpio"), (12, 22, "Sagittarius"),
        (12, 31, "Capricorn"),
    ]
    for end_month, end_day, sign in zodiac_dates:
        if (month, day) <= (end_month, end_day):
            return sign
    return "Capricorn"

zodiac_sign = get_zodiac(birth_month, birth_day)

# ---------- Layered scenery, per zodiac sign (bright/light palette) ----------
def get_bg_scene(sign):
    scenes = {
        "Aries": """
            radial-gradient(circle at 25% 20%, rgba(255,214,170,0.9) 0%, rgba(255,214,170,0) 40%),
            radial-gradient(circle at 75% 75%, rgba(255,160,130,0.6) 0%, rgba(255,160,130,0) 55%),
            linear-gradient(160deg, #fff3e6 0%, #ffd9b8 40%, #ffb199 75%, #ff8a80 100%)
        """,
        "Leo": """
            radial-gradient(circle at 50% 35%, rgba(255,244,200,0.95) 0%, rgba(255,244,200,0) 35%),
            radial-gradient(circle at 50% 35%, rgba(255,200,110,0.55) 15%, rgba(255,200,110,0) 60%),
            linear-gradient(165deg, #fff8e1 0%, #ffe4a3 40%, #ffc670 72%, #ffab5e 100%)
        """,
        "Sagittarius": """
            radial-gradient(circle at 75% 25%, rgba(255,205,170,0.75) 0%, rgba(255,205,170,0) 40%),
            radial-gradient(circle at 20% 70%, rgba(220,170,235,0.55) 0%, rgba(220,170,235,0) 55%),
            linear-gradient(150deg, #fff0f5 0%, #ffd9e8 40%, #ffc4a3 70%, #ffb37a 100%)
        """,
        "Taurus": """
            radial-gradient(circle at 30% 25%, rgba(255,246,190,0.75) 0%, rgba(255,246,190,0) 45%),
            radial-gradient(circle at 65% 70%, rgba(180,230,150,0.65) 0%, rgba(180,230,150,0) 55%),
            linear-gradient(160deg, #f4ffe8 0%, #dcf5b8 40%, #b8e894 70%, #8fce7a 100%)
        """,
        "Virgo": """
            radial-gradient(circle at 35% 20%, rgba(255,250,225,0.85) 0%, rgba(255,250,225,0) 45%),
            radial-gradient(circle at 70% 65%, rgba(240,220,170,0.55) 0%, rgba(240,220,170,0) 55%),
            linear-gradient(160deg, #fffdf5 0%, #fbf1d6 40%, #f0e0ab 70%, #e0c886 100%)
        """,
        "Capricorn": """
            radial-gradient(circle at 60% 20%, rgba(230,245,255,0.85) 0%, rgba(230,245,255,0) 45%),
            radial-gradient(circle at 30% 75%, rgba(170,210,220,0.55) 0%, rgba(170,210,220,0) 55%),
            linear-gradient(165deg, #f2fbff 0%, #d8eef5 40%, #b6dbe4 72%, #94c2ce 100%)
        """,
        "Gemini": """
            radial-gradient(circle at 25% 30%, rgba(220,240,255,0.85) 0%, rgba(220,240,255,0) 45%),
            radial-gradient(circle at 75% 65%, rgba(200,215,255,0.6) 0%, rgba(200,215,255,0) 55%),
            linear-gradient(150deg, #f2f9ff 0%, #d9ecff 40%, #bcdcff 70%, #a3c9ff 100%)
        """,
        "Libra": """
            radial-gradient(circle at 30% 20%, rgba(255,225,240,0.85) 0%, rgba(255,225,240,0) 45%),
            radial-gradient(circle at 70% 70%, rgba(225,200,245,0.6) 0%, rgba(225,200,245,0) 55%),
            linear-gradient(150deg, #fff5fa 0%, #ffe1f0 40%, #ecd0f5 70%, #d5b8ec 100%)
        """,
        "Aquarius": """
            radial-gradient(circle at 65% 25%, rgba(200,250,245,0.85) 0%, rgba(200,250,245,0) 45%),
            radial-gradient(circle at 25% 70%, rgba(150,220,235,0.6) 0%, rgba(150,220,235,0) 55%),
            linear-gradient(160deg, #edfffb 0%, #c9f7ef 40%, #9be8e0 72%, #6fd3cf 100%)
        """,
        "Cancer": """
            radial-gradient(circle at 22% 18%, rgba(255,250,220,0.95) 0%, rgba(255,250,220,0) 30%),
            radial-gradient(circle at 55% 80%, rgba(160,225,220,0.6) 0%, rgba(160,225,220,0) 60%),
            linear-gradient(180deg, #fffdf0 0%, #e7f7ee 45%, #bdebe0 72%, #8fd9cf 100%)
        """,
        "Scorpio": """
            radial-gradient(circle at 60% 30%, rgba(255,200,205,0.75) 0%, rgba(255,200,205,0) 45%),
            radial-gradient(circle at 25% 75%, rgba(255,170,190,0.55) 0%, rgba(255,170,190,0) 55%),
            linear-gradient(180deg, #fff2f4 0%, #ffdce2 45%, #ffb8c6 75%, #f28fa3 100%)
        """,
        "Pisces": """
            radial-gradient(circle at 30% 25%, rgba(225,220,255,0.85) 0%, rgba(225,220,255,0) 45%),
            radial-gradient(circle at 70% 70%, rgba(190,200,250,0.6) 0%, rgba(190,200,250,0) 55%),
            linear-gradient(160deg, #f5f4ff 0%, #e3e0ff 40%, #c9c9f7 70%, #a8b2ec 100%)
        """,
    }
    return scenes.get(sign, scenes["Pisces"]).strip()

bg_scene = get_bg_scene(zodiac_sign)

st.markdown(
    f"""
    <style>
    .stApp {{
        background: {bg_scene};
        background-attachment: fixed;
        transition: background 0.8s ease;
    }}
    .stApp, .stApp p, .stApp span, .stApp label {{
        color: #2b2b33;
    }}
    </style>
    """,
    unsafe_allow_html=True
)

# ---------- Time lived ----------
difference = now - birth_date
days_lived = difference.days
hours_lived = days_lived * 24
seconds_lived = difference.total_seconds()

# ---------- % of life completed ----------
assumed_lifespan_years = 80
total_expected_days = assumed_lifespan_years * 365.25
percent_complete = (days_lived / total_expected_days) * 100

# ---------- Math facts ----------
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

def is_perfect_square(n):
    root = int(n ** 0.5)
    return root * root == n

def is_fibonacci(n):
    a, b = 0, 1
    while a < n:
        a, b = b, a + b
    return a == n

# ---------- Motivational messages ----------
age_messages = {
    16: "The world still feels big and slightly borrowed — that's exactly how it should feel right now.",
    18: "You just stepped into adulthood. The world stops asking permission and starts asking you.",
    21: "Life feels chill right now, and that's allowed. Not every age has to be a grind.",
    22: "Fresh out of the structured chaos of college, figuring out what comes next. That's normal, not a red flag.",
    25: "A quarter century in. You've survived every version of yourself so far — that's worth noticing.",
    30: "A whole decade of lessons behind you now.",
    40: "Halfway through the story, still writing the plot twists yourself.",
    50: "Five decades of showing up. Not everyone gets to say that.",
    60: "Six decades of stories only you carry.",
}

def get_age_message(age):
    if age in age_messages:
        return age_messages[age]
    decade = (age // 10) * 10
    fallback = {
        10: "Still early — the world hasn't asked much of you yet.",
        20: "Your 20s — equal parts thrilling and confusing. Both are fine.",
        30: "Your 30s — steadier hands, clearer head, still plenty left to learn.",
        40: "Your 40s — you've earned some hard-won clarity.",
        50: "Your 50s — perspective this deep doesn't come cheap.",
        60: "Your 60s — a rich, long view of life.",
        70: "Your 70s — decades of living distilled into wisdom.",
    }
    return fallback.get(decade, "Every single year you've lived counts for something.")

# ---------- Trivia ----------
age_trivia = {
    16: "Malala Yousafzai addressed the United Nations at 16.",
    19: "Bill Gates dropped out of Harvard at 19 to co-found Microsoft.",
    25: "J.K. Rowling was 25 when she first started writing Harry Potter on a train.",
    30: "By 30, Barack Obama had graduated Harvard Law and started organizing communities.",
    33: "Alexander the Great had built one of history's largest empires by 33.",
}

def get_age_trivia(age):
    return age_trivia.get(age, "Every age carries someone's turning point — yours is unfolding right now.")

# ---------- Display ----------
st.subheader(f"You are {age} years old")

m1, m2, m3 = st.columns(3)
m1.metric("Days lived", f"{days_lived:,}")
m2.metric("Hours lived", f"{hours_lived:,}")
m3.metric("Seconds lived", f"{seconds_lived:,.0f}")

st.progress(min(percent_complete / 100, 1.0))
st.write(f"You've completed roughly **{percent_complete:.1f}%** of an assumed 80-year life.")

st.write(f"**Zodiac sign:** {zodiac_sign}")

if days_until_birthday == 0:
    st.success("🎉 It's your birthday today!")
else:
    st.write(f"🎂 **{days_until_birthday} days** until your next birthday.")

if is_prime(age):
    st.write(f"✨ Fun fact: {age} is a **prime number**.")
if is_perfect_square(age):
    st.write(f"✨ Fun fact: {age} is a **perfect square**.")
if is_fibonacci(age):
    st.write(f"✨ Fun fact: {age} is a **Fibonacci number**.")

st.info(get_age_message(age))
st.write(f"**Did you know?** {get_age_trivia(age)}")