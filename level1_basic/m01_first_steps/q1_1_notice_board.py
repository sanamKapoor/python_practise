"""
🛠️ Quest 1.1 Exercise: The Village Notice Board

Make your program print EXACTLY this (put your own name after "Hero:"):

==============================
   🐍 VILLAGE NOTICE BOARD 🐍
==============================
Date: 03/12/2026
Hero:	Your Name
Quest:	Make the machine speak
Status: Loading...COMPLETE!
==============================

📜 Rules (this is the fun part):
  1. Don't type 30 "=" signs by hand. Make Python repeat the character.
  2. Pass the date as three SEPARATE items: "03", "12", "2026".
     Don't type "03/12/2026" as one piece of text.
  3. Put a TAB (not spaces) after "Hero:" and after "Quest:".
  4. The "Status" line must come from TWO separate print() calls.
  5. Write at least 3 comments explaining your code.

⭐ Side quest (optional): print the Hero line AND the Quest line
   with ONE single print() call.

Run it with:  python3 q1_1_notice_board.py
When you're done, tell your tutor: check
"""

# ✍️ Write your code below
print("=" * 30) # print = 30 times
print("   🐍 VILLAGE NOTICE BOARD 🐍")
print("=" * 30)
print("Date: ", end="")
print("03", "12", "2026", sep="/") # this would be print as 03/12/2026
print("Hero:\tSanam\nQuest:\tMake the machine speak")
print("Status: Loading", end="...") # next print statement would be in same line
print("COMPLETE!")
print("=" * 30)