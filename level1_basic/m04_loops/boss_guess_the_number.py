"""
⚔️ BOSS: Guess the Number 🎲   (Module 4, +100 XP)

The computer picks a secret number. You have a limited number of attempts
to guess it, with 🔥 hot / 🧊 cold hints along the way. Then: play again?

🎯 Example run (secret numbers: 30, then 77):

🎲 GUESS THE NUMBER 🎲
Pick a number from 1 to 100. You have 7 attempts.

--- Game 1 ---
Attempt 1/7: 50
  📉 Too high! 🧊 Cold.
Attempt 2/7: abc
  ❓ Enter a whole number from 1 to 100.
Attempt 2/7: 20
  📈 Too low! 🌤️ Warm.
Attempt 3/7: 30
  🎉 Correct! The number was 30.
Play again? (y/n): y

--- Game 2 ---
Attempt 1/7: 10
  📈 Too low! 🧊 Cold.
  ... (5 more wrong guesses) ...
Attempt 7/7: 70
  📈 Too low! 🌤️ Warm.
  💀 Out of attempts! The number was 77.
Play again? (y/n): n
==============================
Games played: 2
Games won: 1
==============================

📜 How the game works:
  - The secret is a random whole number from 1 to 100 (BOTH included).
    A NEW secret is picked at the start of EVERY game.
  - There's an empty line before every "--- Game N ---" line.
  - Attempt N/7: the guess must be a whole number from 1 to 100.
    Anything else (abc, 0, 101, -5, empty) prints
        ❓ Enter a whole number from 1 to 100.
    and asks AGAIN with the SAME attempt number (it doesn't use one up!).
  - Right guess  →  🎉 Correct! The number was X.   (the game ends)
  - Wrong guess  →  a direction AND a heat on one line:
        📈 Too low!   or   📉 Too high!
        🔥 Hot!       if it's at most 5 away
        🌤️ Warm.      if it's at most 15 away
        🧊 Cold.      if it's further than that
  - Last attempt wrong  →  its hint line, then
        💀 Out of attempts! The number was X.
  - After EVERY game (won or lost): Play again? (y/n):
        "y" or "yes" (any case, spaces OK) → a new game
        anything else → stop, then print the summary.
  - The game messages start with 2 spaces.

📜 Rules:
  1. The prompts and every line must match EXACTLY.
  2. 🎲 `import random` at the top. Pick the secret with
        random.randint(LOW, HIGH)
     called exactly ONCE per game. (My checker controls the dice! 🎲😈)
  3. 🌀 Use `for...else` for running out of attempts. 🚫 No won/lost flags.
  4. 💂 Honest loops: every loop ends EITHER through its condition OR
     through `break`. No fake guards! (weak spot 👀)
  5. 💥 NEVER crash, whatever the player types.
  6. 🔢 No magic numbers. Changing the range to 1–50, the attempts to 5,
     or the hot/warm distances must take ONE edit each, and every
     message must update too. 🔁 The border and repeated messages are
     stored ONCE.
  7. 🕵️ Secret players: wins on the first try, losses, invalid input
     (several in a row), exact hot/warm boundaries (5 and 15 away), the
     edges 1 and 100, "YES" / " y " / "no" / anything else...

🧪 Testing tip: while you build it, temporarily print the secret so you
   can test winning. Remove that line before you say "check"!

⭐ Side quest: AFTER the final border, print the fewest attempts it took
   to win a game:
        Fewest attempts in a win: 3
   or, if no game was won:
        Fewest attempts in a win: none

Run:  python3 boss_guess_the_number.py      Then tell your tutor: check
"""

# ✍️ Write your code below
import random
START_NUMBER = 1
END_NUMBER = 100
TOTAL_ATTEMPTS = 7
HOT_GAP = 5
WARM_GAP = 15
BORDER = "=" * 30
gamer_number = 1
winning_games = 0
fewest_attempts = 0
print("🎲 GUESS THE NUMBER 🎲")
print(f"Pick a number from {START_NUMBER} to {END_NUMBER}. You have {TOTAL_ATTEMPTS} attempts.")

while True:
  random_number = random.randint(START_NUMBER, END_NUMBER)
  print(f"\n--- Game {gamer_number} ---")
  for attempt in range(1, TOTAL_ATTEMPTS + 1):
      user_input = input(f"Attempt {attempt}/{TOTAL_ATTEMPTS}: ").strip()
      while not user_input.isdigit() or not int(user_input) or int(user_input) < START_NUMBER or int(user_input) > END_NUMBER:
          print(f"  ❓ Enter a whole number from {START_NUMBER} to {END_NUMBER}.")
          user_input = input(f"Attempt {attempt}/{TOTAL_ATTEMPTS}: ").strip()
      user_input = int(user_input)
      if user_input == random_number:
          winning_games += 1
          if not fewest_attempts or fewest_attempts > attempt: fewest_attempts = attempt
          print(f"  🎉 Correct! The number was {random_number}.")
          break
      diff = abs(random_number - user_input)
      print(f"  {'📈 Too low!' if user_input < random_number else '📉 Too high!'} ", end="")
      if diff > WARM_GAP:
          print("🧊 Cold.")
      elif diff <= HOT_GAP:
          print("🔥 Hot!")
      else:
          print("🌤️ Warm.")
  else:
      print(f"  💀 Out of attempts! The number was {random_number}.")
  play_again = input("Play again? (y/n): ").strip().lower()
  if play_again == "yes" or play_again == "y":
      gamer_number += 1
  else:
    print(BORDER)
    print(f"Games played: {gamer_number}")
    print(f"Games won: {winning_games}")
    print(BORDER)
    print(f"Fewest attempts in a win: {fewest_attempts if winning_games else 'none'}")
    break