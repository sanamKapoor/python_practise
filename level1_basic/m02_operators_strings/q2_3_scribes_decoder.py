"""
🛠️ Quest 2.3 Exercise: The Scribe's Decoder 📜

The Scribe hands you a magic word and an old scroll code. Cut them up,
flip them around, and reveal their secrets, using ONLY indexing & slicing.

🎯 Example run (the user typed: dragonfly, EL-1450-007):

📜 THE SCRIBE'S DECODER 📜
Magic word: dragonfly
Scroll code: EL-1450-007
==============================
Word: dragonfly
Letters: 9
First: d | Last: y
Middle: o
Mirror: ylfnogard
Masked: d*******y
Contains "a": True
Palindrome: False
------------------------------
Guild: EL
Year: 1450
Scroll number: 007
Age: 576 years
==============================

📜 What each line means:
  - Middle: the character at index  (length // 2).
  - Mirror: the word written backwards.
  - Masked: the first and last letters stay, EVERY letter in between
    becomes a *  (so the masked word is just as long as the original).
  - Palindrome: True if the word reads the same backwards (like "level").
  - Scroll codes ALWAYS look like  GG-YYYY-NNN :
      2-letter guild, dash, 4-digit year, dash, 3-digit scroll number.
  - Age: how many years old the scroll is (it's 2026 now).

📜 Rules:
  1. The 2 prompts must match EXACTLY.
  2. No if, no loops, no string methods like .upper() or .split()
     (those come in Quest 2.4). Indexing, slicing, len, in, and the
     operators you already know are ALL you need. ✂️
  3. Call len(word) only ONCE: store it in a variable and reuse it.
     (Remember the duplicated-logic weak spot? 🔁)
  4. Use a constant: CURRENT_YEAR = 2026.
  5. Every True/False must be CALCULATED. Never type True or False yourself!
  6. Print the year and the scroll number EXACTLY as they appear in the
     code. "007" must stay "007"! 🕵️
  7. 🕵️ Secret scrolls will test short words, long words, palindromes,
     and years with leading zeros. Words always have at least 2 letters.

⭐ Side quest: AFTER the final border, print the word with its two halves
   swapped, split at the same (length // 2) point:
      Swapped: onflydrag        (drag | onfly  →  onfly + drag)

Run:  python3 q2_3_scribes_decoder.py      Then tell your tutor: check
"""

# ✍️ Write your code below
CURRENT_YEAR = 2026
print("📜 THE SCRIBE'S DECODER 📜")
word = input("Magic word: ")
code = input("Scroll code: ")
print("=" * 30)
print(f"Word: {word}")
word_len = len(word)
mid = word_len // 2
print(f"Letters: {word_len}")
print(f"First: {word[0]} | Last: {word[-1]}")
print(f"Middle: {word[mid]}")
print(f"Mirror: {word[::-1]}")
print(f"Masked: {word[0]}{'*' * (word_len - 2)}{word[-1]}")
print(f'Contains "a": {'a' in word}')
print(f"Palindrome: {word == word[::-1]}")
print("-" * 30)
print(f"Guild: {code[0:2]}")
year = code[3:7]
print(f"Year: {year}")
print(f"Scroll number: {code[8:11]}")
print(f"Age: {CURRENT_YEAR - int(year)} years")
print("=" * 30)
print(f"Swapped: {word[mid:word_len]}{word[0:mid]}")
