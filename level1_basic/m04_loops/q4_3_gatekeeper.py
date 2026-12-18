"""
🛠️ Quest 4.3 Exercise: The Gatekeeper 🚪

A stone gatekeeper blocks the road and asks a riddle. You get 3 tries.
Answer right and the gate opens. Run out of tries and it stays shut.

🎯 Example run (the user typed: "" (just Enter), guitar, " PIANO "):

🚪 THE GATEKEEPER 🚪
"What has keys but can't open locks?"
Try 1/3:
  🤐 Silence wastes a try. Tries left: 2
Try 2/3: guitar
  ❌ Wrong! Tries left: 1
Try 3/3:  PIANO
  ✅ Correct! The gate opens.
==============================

🎯 Example run 2 (the user typed: drum, door, flute):

🚪 THE GATEKEEPER 🚪
"What has keys but can't open locks?"
Try 1/3: drum
  ❌ Wrong! Tries left: 2
Try 2/3: door
  ❌ Wrong! Tries left: 1
Try 3/3: flute
  ❌ Wrong! Tries left: 0
  🔒 Out of tries. The gate stays shut.
==============================

📜 How the gate works:
  - The answer is "piano". Any case and extra spaces around it are OK.
  - The prompt shows the try number and the max:  Try N/3:
  - An empty answer (or only spaces) is silence. Silence still uses up
    a try!  →  🤐 Silence wastes a try. Tries left: X
  - A wrong answer  →  ❌ Wrong! Tries left: X
  - The right answer  →  ✅ Correct! The gate opens.   (stop asking!)
  - If all tries are used up without the right answer, print
        🔒 Out of tries. The gate stays shut.
  - Every message starts with 2 spaces. The border comes last.

📜 Rules:
  1. The prompt and every line must match EXACTLY.
  2. Use a `for` loop with range() for the tries (not `while`).
  3. Use `break` when the answer is right.
  4. Use `continue` for silence. After it, the wrong-answer line should
     NOT need an `else` or `elif`. 😉
  5. Use `for...else` for "Out of tries". 🚫 NO flag variables
     (like solved = False)!
  6. 🔢 No magic numbers. Changing the max tries from 3 to 5 must take
     ONE edit. 🔁 The border and the answer are stored once.
  7. 🕵️ Secret travelers: right on the first try, right on the last try,
     only silence, all wrong, UPPERCASE answers with spaces...

⭐ Side quest: AFTER the border, print a rating:
        Rating: ⭐⭐⭐   ← solved on try 1 (one star per try left, plus one)
        Rating: ⭐     ← solved on the last try
        Rating: 💀     ← the gate stayed shut
   (Hint: the "no break" branch can set something too. 🌀)

Run:  python3 q4_3_gatekeeper.py      Then tell your tutor: check
"""

# ✍️ Write your code below
BORDER = "=" * 30
CORRECT_ANSWER = "piano"
TOTAL_TRIES = 3
print("🚪 THE GATEKEEPER 🚪")
print("\"What has keys but can't open locks?\"")
for trial in range(1, TOTAL_TRIES + 1):
    trial_left = TOTAL_TRIES - trial
    answer = input(f"Try {trial}/{TOTAL_TRIES}: ").strip().lower()
    if answer == CORRECT_ANSWER:
        rating = '⭐' * (trial_left + 1)
        print("  ✅ Correct! The gate opens.")
        break
    elif not answer:
        print(f"  🤐 Silence wastes a try. Tries left: {trial_left}")
        continue
    print(f"  ❌ Wrong! Tries left: {trial_left}")
else: 
    rating = '💀'
    print("  🔒 Out of tries. The gate stays shut.")
print(BORDER)
print(f"Rating: {rating}")