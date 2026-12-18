"""
🛠️ Quest 4.2 Exercise: The Rune Forge 🔨

A blacksmith forges magic runes from words. The forge studies the word,
strikes once per vowel, and then cools down once per consonant.

🎯 Example run (the user typed: Fire Bolt):

🔨 THE RUNE FORGE 🔨
Rune word: Fire Bolt
==============================
Rune: Fire Bolt
Letters: 8 | Vowels: 3 | Consonants: 5
Echo: tloB eriF
==============================
Strike 1: 🔨
Strike 2: 🔨🔨
Strike 3: 🔨🔨🔨
Cooling: 5... 4... 3... 2... 1... ❄️

📜 How the forge works:
  - Rune word: strip the spaces around it. If nothing is left (empty or
    only spaces), print this and ask again (as many times as needed):
        ❓ The forge needs a word.
  - Letters: only real letters count. Spaces, digits and symbols like
    "!" are NOT letters.  🆕 Tool: "a".isalpha() → True, "4".isalpha() → False
  - Vowels: a e i o u, in ANY case ("A" counts!). y is NOT a vowel.
  - Consonants: letters that are not vowels.
  - Echo: the whole word backwards (spaces and symbols included).
  - Strikes: one line per vowel. Strike N has N hammers.
    If there are NO vowels, print this line instead of the strikes:
        💨 No vowels. The forge stays cold.
  - Cooling: count down from the number of consonants to 1, then ❄️.
    With 0 consonants the line is just:  Cooling: ❄️
  - The 2 messages (❓ and 💨) start with 2 spaces.

📜 Rules:
  1. The prompt and every line must match EXACTLY.
  2. Use `for` loops for the counting, the echo, the strikes and the
     countdown. (A `while` is fine for re-asking the word.)
  3. 🚫 NO slicing for the echo. [::-1] is off-limits! Build it letter by
     letter with an accumulator. 🧩 (Think: where does each new letter go?)
  4. The hammers are made with string * number, not typed by hand.
  5. 🔢 No magic numbers. 🔁 The border, vowels and messages are stored ONCE.
  6. 🕵️ Secret runes: empty words, words with no vowels, words with no
     consonants, UPPERCASE vowels, digits and symbols, one-letter words...

⭐ Side quest: AFTER the Cooling line, print every 2nd character of the
   word (starting with the first, spaces included). No slicing!
        Whisper: Fr ot
   (Hint: range() can jump. 🦘 And you already know word[i].)

Run:  python3 q4_2_rune_forge.py      Then tell your tutor: check
"""

# ✍️ Write your code below
BORDER = "=" * 30
letters_count = 0
vowels_count = 0

print("🔨 THE RUNE FORGE 🔨")
word = input("Rune word: ").strip()
while not word:
  print("  ❓ The forge needs a word.")
  word = input("Rune word: ").strip()
print(BORDER)
print(f"Rune: {word}")
for ch in word.lower():
  if ch.isalpha():
    letters_count += 1
  if ch in "aeiou":
    vowels_count += 1
consonants_count = letters_count - vowels_count
print(f"Letters: {letters_count} | Vowels: {vowels_count} | Consonants: {consonants_count}")
reverse_word = ""
for ch in range(len(word) - 1, -1, -1):
  reverse_word += word[ch]
print(f"Echo: {reverse_word}")
print(BORDER)
if vowels_count:
  for i in range(1, vowels_count + 1):
    print(f"Strike {i}: {'🔨' * i}")
else:
  print("  💨 No vowels. The forge stays cold.")

print("Cooling: ", end="")
for i in range(consonants_count, 0, -1):
  print(i, end="... ")
print("❄️")
whisper_word = ""
for ch in range(0, len(word), 2):
  whisper_word += word[ch]
print(f"Whisper: {whisper_word}")