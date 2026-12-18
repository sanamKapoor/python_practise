"""
🛠️ Quest 4.4 Exercise: The Spell Duel ⚔️

Two wizards shout their spells at the same moment. The duel judge
compares them letter by letter, then draws a "match map" that shows
EVERY letter of spell 1 against EVERY letter of spell 2.

🎯 Example run (the user typed: Fire, fear):

⚔️ THE SPELL DUEL ⚔️
Wizard 1 spell: Fire
Wizard 2 spell: fear
==============================
  #1: f vs f ✅
  #2: i vs e ❌
  #3: r vs a ❌
  #4: e vs r ❌
Matches: 1/4
==============================
f | 🟩⬛⬛⬛
i | ⬛⬛⬛⬛
r | ⬛⬛⬛🟩
e | ⬛🟩⬛⬛

🎯 Example run 2 (the user typed: ice, fireball). The spells have
different lengths!

  #1: i vs f ❌
  #2: c vs i ❌
  #3: e vs r ❌
  ✂️ 5 extra letters ignored.
Matches: 0/3
==============================
i | ⬛🟩⬛⬛⬛⬛⬛⬛
c | ⬛⬛⬛⬛⬛⬛⬛⬛
e | ⬛⬛⬛🟩⬛⬛⬛⬛

📜 How the duel works:
  - Both spells: strip the spaces around them and make them lowercase.
    If a spell is empty (or only spaces), print this and ask THAT
    wizard again (as many times as needed):
        ❓ A wizard must say something.
  - Part 1, the duel: compare the spells position by position:
        #N: <letter 1> vs <letter 2> ✅   (or ❌ if they differ)
    Only as many positions as the SHORTER spell has.
  - If the spells have different lengths, print right after the pairs:
        ✂️ X extra letters ignored.      (X = the length difference)
  - Matches: <matches>/<pairs compared>
  - Part 2, the match map: one row per letter of spell 1. Each row has
    one square per letter of spell 2: 🟩 if the two letters are the same,
    ⬛ if they're different.
  - The ❓, #N and ✂️ lines start with 2 spaces.

📜 Rules:
  1. The prompts and every line must match EXACTLY.
  2. Part 1 uses zip() to pair the letters. 🚫 No spell1[i] indexing!
  3. The #N numbers come from enumerate() with start=. 🚫 No manual
     counter like n += 1 for the numbering!
  4. Part 2 is a NESTED loop.
  5. 🔢 No magic numbers. 🔁 The border, the squares 🟩⬛ and the repeated
     messages are stored ONCE.
  6. 🕵️ Secret duels: identical spells in different case, different
     lengths (either one longer!), empty spells, one-letter spells...

⭐ Side quest: AFTER the match map, print the longest run of matches IN A
   ROW from Part 1:
        Longest streak: 2      (for "abcab" vs "abxab": ab ✅✅, c ❌, ab ✅✅)
        Longest streak: 0      (no matches at all)
   (Hint: you need TWO numbers: the current streak and the best so far. 🏔️
    What happens to the current one when a ❌ comes along?)

Run:  python3 q4_4_spell_duel.py      Then tell your tutor: check
"""

# ✍️ Write your code below
INVALID_WIZARD = "  ❓ A wizard must say something."
WIZARD_01_INPUT_MSG = "Wizard 1 spell: "
WIZARD_02_INPUT_MSG = "Wizard 2 spell: "
BORDER = "=" * 30
MATCH_EMOJI = '✅'
MATCH_BOX = '🟩'
UNMATCH_EMOJI = '❌'
UNMATCH_BOX = '⬛'
print("⚔️ THE SPELL DUEL ⚔️")
spell_1 = input(WIZARD_01_INPUT_MSG).strip().lower()
while not spell_1:
    print(INVALID_WIZARD)
    spell_1 = input(WIZARD_01_INPUT_MSG).strip().lower()
spell_2 = input(WIZARD_02_INPUT_MSG).strip().lower()
while not spell_2:
    print(INVALID_WIZARD)
    spell_2 = input(WIZARD_02_INPUT_MSG).strip().lower()
print(BORDER)
match_count = 0
current_streak = 0
longest_streak = 0
for index, (letter_1, letter_2) in enumerate(zip(spell_1, spell_2), start=1):
    if letter_1 == letter_2: 
        match_count += 1
        current_streak += 1
    else:
        current_streak = 0
    print(f"  #{index}: {letter_1} vs {letter_2} {MATCH_EMOJI if letter_1 == letter_2 else UNMATCH_EMOJI}")
    if current_streak > longest_streak: longest_streak = current_streak
spell_1_len = len(spell_1)
spell_2_len = len(spell_2)
letter_diff = abs(spell_1_len - spell_2_len)
if letter_diff: print(f"  ✂️ {letter_diff} extra letters ignored.")
print(f"Matches: {match_count}/{index}")
print(BORDER)
for letter_1 in spell_1:
    print(f"{letter_1} | ", end="")
    for letter_2 in spell_2:
        print(f"{MATCH_BOX if letter_1 == letter_2 else UNMATCH_BOX}", end="")
    print()
print(f"Longest streak: {longest_streak}")