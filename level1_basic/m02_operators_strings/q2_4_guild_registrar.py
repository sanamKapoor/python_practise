"""
🛠️ Quest 2.4 Exercise: The Guild Registrar 🪪

Adventurers fill in the guild form in a hurry: random CAPS, extra spaces,
commas everywhere. Your job: clean up the mess and print a neat member card.

🎯 Example run (the user typed the messy values shown after each prompt):

🪪 GUILD REGISTRATION 🪪
Full name:    aria   STORMWIND
Email:   Aria.Storm@GUILD.com
Gold: 1,250.5
Skills (comma separated): sword , bow,  magic

========= MEMBER CARD ==========
Name      | Aria Stormwind
Username  | aria.storm
Email     | aria.storm@guild.com
Gold      | 1,250.50
Skills    | SWORD | BOW | MAGIC (3)
Initials  | A.S.
================================

📜 What each line means:
  - Name: Title Case, exactly ONE space between the words, none at the ends.
  - Username: everything in the cleaned email BEFORE the @.
  - Email: no spaces at the ends, all lowercase.
  - Gold: the user may type commas (1,250.5). Show it with thousands
    separators and exactly 2 decimals.
  - Skills: UPPERCASE, separated by " | ", followed by how many skills
    there are, in brackets. Skills are always single words.
  - Initials: first letter of the first name, a dot, first letter of
    the last name, a dot.

📜 Rules:
  1. The 4 prompts must match EXACTLY.
  2. Still no if and no loops. String methods and f-strings are your tools.
  3. The title line is 32 characters wide. Build it with f-string
     fill + center + width. Don't type the = signs yourself! 🎨
  4. Each label (Name, Username, ...) must be padded to a width of 10
     with an f-string, not by typing spaces. (Width = TOTAL width! 📐)
  5. Clean each input ONCE, store the clean version in a variable,
     and reuse it. 🔁
  6. 🕵️ Secret adventurers will test: lots of extra spaces everywhere,
     MIXED case, a single skill, big amounts of gold, and 0 gold.
     Names are always exactly 2 words (first + last).

⭐ Side quest: AFTER the final border, show how much of the guild's
   treasury goal of 5,000 gold this member's gold covers, as a percentage
   with 1 decimal:
      Treasury goal: 25.0%

Run:  python3 q2_4_guild_registrar.py      Then tell your tutor: check
"""

# ✍️ Write your code below
WIDTH = 10
DASH_WIDTH = 32
print("🪪 GUILD REGISTRATION 🪪")
full_name = input("Full name: ").strip()
email = input("Email: ").strip().lower()
gold = float(input("Gold: ").replace(",", ""))
skills = input("Skills (comma separated): ").strip().replace(" ", '')
print(f"\n{' MEMBER CARD ':=^{DASH_WIDTH}}")
first_and_last_name_list = full_name.title().split()
print(f"{'Name':<{WIDTH}}| {" ".join(first_and_last_name_list)}")
username = email.split('@')[0]
print(f"{'Username':<{WIDTH}}| {username}")
print(f"{'Email':<{WIDTH}}| {email}")
print(f"{'Gold':<{WIDTH}}| {gold:,.2f}")
skills = skills.upper().split(',')
print(f"{'Skills':<{WIDTH}}| {" | ".join(skills)} ({len(skills)})")
first_name_letter = first_and_last_name_list[0][0]
last_name_letter = first_and_last_name_list[1][0]
print(f"{'Initials':<{WIDTH}}| {first_name_letter}.{last_name_letter}.")
print("=" * DASH_WIDTH)