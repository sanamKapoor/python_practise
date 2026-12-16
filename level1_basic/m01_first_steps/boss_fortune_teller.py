"""
⚔️ MODULE 1 BOSS: The Fortune Teller 🔮

The crystal ball asks 4 questions, then reveals a (very scientific 🙃) fortune card.

🎯 Example run (the user typed: Mira, 2000, pizza, 7.5):

🔮🔮🔮🔮🔮🔮🔮🔮🔮🔮🔮🔮🔮🔮🔮
  THE FORTUNE TELLER SEES ALL
🔮🔮🔮🔮🔮🔮🔮🔮🔮🔮🔮🔮🔮🔮🔮
Your name? Mira
Year you were born? 2000
Favourite food? pizza
Hours you sleep per night? 7.5
...the crystal ball is thinking...
==============================
✨ FORTUNE CARD FOR: Mira ✨
Age today:	26
Days on Earth:	about 9490
Lucky number:	195
Energy level:	⭐⭐⭐⭐⭐⭐⭐
------------------------------
In 2050, at age 50, you will open
a world-famous pizza shop called "Mira's pizza Palace".
------------------------------
Fortune code: Mira-2000-195
==============================

🔮 How the crystal ball works:
  - Age today      = 2026 minus the birth year
  - Days on Earth  = age x 365
  - Lucky number   = sleep hours x age, decimals CUT OFF
  - Energy level   = one ⭐ per FULL hour of sleep (7.5 hours → 7 stars)
  - The future     = their age in the year 2050
  - Fortune code   = name-birthyear-luckynumber

📜 Rules:
  1. The 4 prompts must match EXACTLY (note the space after each "?").
  2. Store 2026 and 2050 as CONSTANTS (UPPER_CASE names), used in the math.
  3. Convert the birth year to int and the sleep hours to float right away.
  4. Borders: 15 🔮, 30 "=", 30 "-". None typed by hand.
  5. A TAB after each of the 4 stat labels (Age today, Days on Earth, ...).
  6. The fortune code is built as ONE string with + and stored in a variable.
  7. Nothing hard-coded! 🕵️ Secret customers will be tested.
  8. At least 3 comments that explain WHY, not what.

⚠️ Two warnings from the crystal ball:
  - Your old enemy, the DOUBLE SPACE, is hiding in this card. Watch every line. 👻
  - One line contains BOTH a ' and a " ... find a way to print it. 🤔

Run:  python3 boss_fortune_teller.py      Then tell your tutor: check
"""

# ✍️ Write your code below
CURRENT_YEAR = 2026 # constants should be declared on top of the program for good practise
FUTURE_YEAR = 2050
print("🔮" * 15)
print("   THE FORTUNE TELLER SEES ALL")
print("🔮" * 15)
name = input("Your name? ")
birth_year = int(input("Year you were born? "))
favourite_food = input("Favourite food? ")
sleep_hours = float(input("Hours you sleep per night? "))
print("...the crystal ball is thinking...")
print("=" * 30)
print(f"✨ FORTUNE CARD FOR: {name} ✨")
age = CURRENT_YEAR - birth_year
print(f"Age today:\t{age}")
print(f"Days on Earth:\tabout {age * 365}")
lucky_number = int(sleep_hours * age)
print(f"Lucky number:\t{lucky_number}")
print(f"Energy level:\t{"⭐" * int(sleep_hours)}")
print("-" * 30)
future_age = FUTURE_YEAR - birth_year
print(f'In {FUTURE_YEAR}, at age {future_age}, you will open\na world-famous {favourite_food} shop called "{name}\'s {favourite_food} Palace".') # added \ before 's as we are using the ' to wrap the whole string so that it will not consider it as close or end there
print("-" * 30)
fortune_code = name + '-' + str(birth_year) + '-' + str(lucky_number) # need to convert birt_year and lucky_number to str as we have to make a string code here and store in a variable
print("Fortune code:", fortune_code)
print("=" * 30)