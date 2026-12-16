"""
🛠️ Quest 2.1 Exercise: The Loot Splitter 🪙

A party of heroes returns to the Market Square with gold. Split it fairly!

🎯 Example run (the user typed: 1000, 3, 135, 22):

🪙 THE LOOT SPLITTER 🪙
Gold found? 1000
Party size? 3
Quest length in minutes? 135
Starting hour (0-23)? 22
==============================
Each hero gets: 333 gold
Exact share would be: 333.33 gold
Left for the tavern: 1 gold
Quest time: 2h 15min
Back home at hour: 0
Party bonus XP: 8
==============================

🧮 How it works:
  - Each hero gets      = whole gold coins each (coins can't be cut!)
  - Exact share         = the true division, rounded to 2 decimal places
  - Left for the tavern = the coins that couldn't be split evenly
  - Quest time          = the minutes shown as hours + minutes
  - Back home at hour   = starting hour + FULL hours of the quest, on a 24h clock
                          (22 + 2 hours = 24 → that's hour 0 on a clock! ⏰)
  - Party bonus XP      = 2 to the power of the party size

📜 Rules:
  1. The 4 prompts must match EXACTLY.
  2. Use // and % for the split, the leftovers, the time and the clock.
  3. Use round() for the exact share and ** for the bonus XP.
  4. Nothing hard-coded! 🕵️ Secret parties will be tested. Some go on
     VERY long quests (more than a day!) and some start late at night.
  5. 👻 No double spaces. (You know the enemy by now.)

⭐ Side quest: AFTER the final border, add one extra line that shows long
   quests in days too, e.g. 1500 minutes →  Long quest: 1d 1h 0min
   (Hint-free challenge: it's a chain of // and %. 😉)

Run:  python3 q2_1_loot_splitter.py      Then tell your tutor: check
"""

# ✍️ Write your code below
print("🪙 THE LOOT SPLITTER 🪙")
gold = int(input("Gold found? "))
party_size = int(input("Party size? "))
quest_mins = int(input("Quest length in minutes? "))
starting_hours = int(input("Starting hour (0-23)? "))
print("=" * 30)
print(f"Each hero gets: {gold // party_size} gold")
print(f"Exact share would be: {round((gold / party_size), 2)} gold")
print(f"Left for the tavern: {gold % party_size} gold")
print(f"Quest time: {quest_mins // 60}h {quest_mins % 60}min")
print(f"Back home at hour: {(starting_hours + (quest_mins // 60)) % 24}")
print(f"Party bonus XP: {2 ** party_size}")
print("=" * 30)
days = quest_mins // (60 * 24)
hours = (quest_mins % (60 * 24)) // 60
mins = quest_mins % 60
print(f"Long quest: {days}d {hours}h {mins}min")
