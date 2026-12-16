"""
🛠️ Quest 2.2 Exercise: The Gate Guard 💂

You are the guard at the Market gate. Ask each traveler some questions,
then decide (with pure LOGIC) whether they're allowed in.

🎯 Example run (the user typed: Mira, 15, 25, no):

💂 THE MARKET GATE 💂
Your name? Mira
Your age? 15
Gold in pouch? 25
Royal pass? (yes/no) no
==============================
Traveler: Mira
Old enough (16+): False
Can pay toll (10+ gold): True
Teen (13-19): True
On wanted list: False
Royal pass: False
------------------------------
ALLOWED IN: False
==============================

📜 The gate's laws:
  - Anyone named Grimm is WANTED and may NEVER enter. 🚫
  - A royal pass lets you in no matter your age or gold. 👑
  - Without a pass, you must be old enough (16+) AND able to pay the toll (10+ gold).
  - If the traveler just presses Enter for their name, they're called "Stranger".

📜 Rules:
  1. The 4 prompts must match EXACTLY (including "(yes/no) ").
  2. Every True/False must be CALCULATED with comparisons and logic.
     Never type True or False yourself!
  3. Use constants: MIN_AGE = 16, TOLL = 10, WANTED_NAME = "Grimm".
  4. The teen check must be ONE chained comparison.
  5. "Stranger" comes from the `or` fallback trick, not an if.
  6. The "ALLOWED IN" answer must follow ALL the gate's laws. Watch the
     order of and / or. Parentheses are your friend! 🛡️
  7. 🕵️ Secret travelers will test every law, including EXACT boundaries
     (age exactly 16? gold exactly 10?).

⭐ Side quest: AFTER the final border, print  Toll owed: 10  (or 0 for royal
   pass holders), calculated with NO if, using the bool magic from Quest 1.3. ✨

Run:  python3 q2_2_gate_guard.py      Then tell your tutor: check
"""

# ✍️ Write your code below
MIN_AGE = 16
TOLL = 10
WANTED_NAME = "Grimm"
print("💂 THE MARKET GATE 💂")
name = input("Your name? ")
age = int(input("Your age? "))
gold_in_pouch = int(input("Gold in pouch? "))
has_royal_pass = input("Royal pass? (yes/no) ")
print("=" * 30)
print(f"Traveler: {name or "Stranger"}")
print(f"Old enough (16+): {age >= MIN_AGE}")
print(f"Can pay toll (10+ gold): {gold_in_pouch >= TOLL}")
print(f"Teen (13-19): {13 <= age <= 19}")
print(f"On wanted list: {name == WANTED_NAME}")
has_royal_pass = has_royal_pass == 'yes'
print(f"Royal pass: {has_royal_pass}")
print('-' * 30)
print(f"ALLOWED IN: {name != WANTED_NAME and (has_royal_pass or (age >= MIN_AGE and gold_in_pouch >= TOLL))}")
print('=' * 30)
print(f"Toll owed: {int(not has_royal_pass) and TOLL}")