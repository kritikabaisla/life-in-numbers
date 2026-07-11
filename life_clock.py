from datetime import datetime
birth_year=int(input("enter your birth year: "))
birth_month=int(input("enter your birth month: "))
birth_day=int(input("enter your birth date: "))
birth_date=datetime(birth_year,birth_month,birth_day)
now=datetime.now()
diffrence=now-birth_date
days_lived=diffrence.days
hours_lived=diffrence.days*24
seconds_lived=diffrence.total_seconds()
print(f"Days lived: {days_lived}")
print(f"Hours lived: {hours_lived}")
print(f"Seconds lived: {seconds_lived}")
age=now.year-birth_date.year
if(now.month,now.day)<(birth_date.month,birth_date.day):
    age-=1
    print(f"age= ",age)
assumed_lifespan_years = 80
total_expected_days = assumed_lifespan_years * 365
percent_complete = (days_lived / total_expected_days) * 100
def is_prime(n):
    if n<2:
        print("your age is not a prime number")
        return False
    for i in range(2,n):
        if n%i==0:
            print("your age is not a prime number")
            return False
        print("your age is a prime number")
        return True
is_prime(age)
def is_perfectsquare(n):
    root=int(n**0.5)
    if root * root == n:
        print("your age is a perfect square")
        return True
    else:
        print("your age is not a perfect square")
        return False
is_perfectsquare(age)
def is_fibonacci(n):
    a,b=0,1
    while a<n:
        a,b=b,a+b
    if a==n:
        print("your age is a fibonacci number")
    else:
        print("your age is not a fibocci number")
is_fibonacci(age)
#2nd part
def get_zodiac(month,day):
    zodiac_dates = [
        (1, 20, "Capricorn"), (2, 19, "Aquarius"), (3, 20, "Pisces"),
        (4, 20, "Aries"), (5, 21, "Taurus"), (6, 21, "Gemini"),
        (7, 22, "Cancer"), (8, 23, "Leo"), (9, 23, "Virgo"),
        (10, 23, "Libra"), (11, 22, "Scorpio"), (12, 22, "Sagittarius"),
        (12, 31, "Capricorn"),
    ]
    for end_month,end_day,sign in zodiac_dates:
        if (month, day) <= (end_month, end_day):
            print("your zodiac sign is",zodiac_dates)
            return sign
age_messages = {
    16: "The world still feels big and slightly borrowed — that's exactly how it should feel right now.",
    18: "You just stepped into adulthood. The world stops asking permission and starts asking you. Enjoy the wobble — everyone has it.",
    20: "Out of your teens, not fully anywhere else yet. This in-between is quietly important.",
    21: "Life feels chill right now, and that's allowed. Not every age has to be a grind.",
    22: "Fresh out of the structured chaos of college, figuring out what comes next. Uncertainty here isn't a red flag — it's just the process.",
    25: "A quarter century in. You've survived every version of yourself so far — that's worth noticing.",
    30: "A whole decade of lessons behind you now. You know yourself better than you did at 20, even when it doesn't feel that way.",
    40: "Halfway through the story, still writing the plot twists yourself.",
    50: "Five decades of showing up. Not everyone gets to say that.",
    60: "Six decades of stories only you carry. That's not just age — that's a whole library.",
    75: "A lifetime of quiet, hard-won wisdom sits behind this number.",
    90: "Nine decades witnessed. Very few people get to see this much of the world change.",
}

def get_age_message(age):
    if age in age_messages:
        return age_messages[age]
    decade = (age // 10) * 10
    fallback = {
        10: "Still early — the world hasn't asked much of you yet, and that's a gift.",
        20: "Your 20s — equal parts thrilling and confusing. Both are fine.",
        30: "Your 30s — steadier hands, clearer head, still plenty left to learn.",
        40: "Your 40s — you've earned some hard-won clarity about what actually matters.",
        50: "Your 50s — perspective this deep doesn't come cheap, and you've paid for it.",
        60: "Your 60s — a rich, long view of life that younger people can only borrow from you.",
        70: "Your 70s — decades of living distilled into wisdom worth listening to.",
    }
    return fallback.get(decade, "Every single year you've lived counts for something — this one included.")
print(get_age_message(age))   
age_trivia = {
    16: "Malala Yousafzai addressed the United Nations at 16, months after surviving an assassination attempt.",
    17: "Mark Zuckerberg was coding early versions of what became Facebook-adjacent projects around this age.",
    19: "Bill Gates dropped out of Harvard at 19 to co-found Microsoft.",
    21: "Emma Watson graduated from Brown University around this age while still acting.",
    22: "Serena Williams turned professional in tennis at 14, but by 22 she'd already won multiple Grand Slam titles.",
    25: "J.K. Rowling was 25 when she first started writing Harry Potter on a train.",
    27: "Many musicians who died at 27 (Jimi Hendrix, Amy Winehouse) had already produced their most iconic work by this age.",
    30: "Barack Obama was elected to the Illinois State Senate at 34; by 30 he'd already graduated Harvard Law and started organizing communities.",
    33: "Alexander the Great had built one of history's largest empires by 33.",
}

def get_age_trivia(age):
    return age_trivia.get(age, "Every age carries someone's turning point — yours is unfolding right now.")
print(get_age_trivia(age))   
print("=" * 40)
print(f"You have been alive for:")
print(f"  {days_lived:,} days")
print(f"  {hours_lived:,} hours")
print(f"  {seconds_lived:,.0f} seconds")
print(f"\nYou are {age} years old.")
print(f"You've completed roughly {percent_complete:.1f}% of an assumed {assumed_lifespan_years}-year life.")
print(f"\nYour zodiac sign: {get_zodiac(birth_month, birth_day)}")

if is_prime(age):
    print(f"Fun fact: {age} is a prime number.")
if is_perfectsquare(age):
    print(f"Fun fact: {age} is a perfect square.")
if is_fibonacci(age):
    print(f"Fun fact: {age} is a Fibonacci number.")

print(f"\n{get_age_message(age)}")
print(f"\nDid you know? {get_age_trivia(age)}")
print("=" * 40)