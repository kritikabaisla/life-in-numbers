# ⏳ Your Life in Numbers

A fun, interactive Streamlit app that turns your birth date into a personalized snapshot of your life — how long you've lived, how much of an assumed lifespan you've completed, your zodiac sign, and a bit of math trivia about your age, all wrapped in a scenery-inspired background that shifts based on your zodiac sign.

🔗 **Live app:** https://life-in-numbers-c2asq8cmdunjiyqjbrnjww.streamlit.app/

---

## ✨ Features

**Time lived, broken down**
Select your birth year, month, and date from simple dropdowns, and instantly see how many days, hours, and seconds you've been alive — calculated using real calendar math, not rough estimates.

**Accurate age calculation**
Correctly accounts for whether your birthday has already happened this year, so the age shown is always precise, not just `current year − birth year`.

**Life-completion percentage**
A progress bar showing roughly what percentage of an assumed 80-year lifespan you've lived so far — a lighthearted way to visualize time.

**Countdown to your next birthday**
Calculates exactly how many days remain until your next birthday, correctly handling edge cases like birthdays that have already passed this year and leap-day (Feb 29) birthdays.

**Zodiac sign + scenic background**
Your zodiac sign is calculated from your birth date, and the entire app background changes to match it — sunrise tones for fire signs (Aries, Leo, Sagittarius), sunlit meadows for earth signs (Taurus, Virgo, Capricorn), breezy skies for air signs (Gemini, Libra, Aquarius), and dreamy tides for water signs (Cancer, Scorpio, Pisces). The background updates live as you change the date.

**Number theory fun facts**
Checks whether your current age is a **prime number**, a **perfect square**, or a **Fibonacci number**, and surfaces it as a fun fact if so.

**Motivational message + trivia**
A short, warm message tailored to your age (or age decade), plus a "did you know" trivia fact connecting your age to a notable historical moment or figure.

---

## 🧠 How it works

- **Date math** is handled using Python's built-in `datetime` module — subtracting two dates gives a `timedelta` object, from which exact days/hours/seconds are derived.
- **Zodiac sign lookup** compares the birth date against a list of sign boundary dates using tuple comparison, so month and day are checked together in one step.
- **Background scenery** is generated entirely with layered CSS `radial-gradient` and `linear-gradient` values (no external images), injected into the page via Streamlit's `st.markdown()` with `unsafe_allow_html=True`.
- **Number theory checks** (prime, perfect square, Fibonacci) are implemented from scratch as small standalone functions, rather than using an external library — partly for the practice, partly to keep the app dependency-light.
- **Reactivity** comes for free from how Streamlit works: the entire script re-runs top to bottom every time a dropdown changes, so results and the background update live with no extra event-handling code.

---

## 🛠️ Built with

- **Python** — date/time logic, age calculation, number theory checks
- **Streamlit** — interactive web interface and deployment
- **Custom CSS** — layered gradient backgrounds per zodiac sign, injected via Streamlit

---

## 📁 Project structure
life-in-numbers/

|__life_clock.py

├── app.py              # Main Streamlit app — all logic and UI

├── requirements.txt    # Python dependencies

└── README.md

## 💭 Why I built this

Mostly for fun, and to get hands-on practice with core Python concepts — `datetime` handling, functions, dictionaries, conditional logic, and loops — while also learning how to build and deploy an actual interactive web app from scratch, end to end, using Streamlit and GitHub.

---

*Built as a personal learning project — not intended to be taken too seriously, just something fun to build and share.*
