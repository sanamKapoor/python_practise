"""
🛠️ Quest 1.2 Exercise: Rename the Mess 🧹

The storekeeper's code WORKS, but nobody can understand it.

PART A: Rename every variable below to a clear, conventional name.
        The first 3 lines of output must stay exactly the same.
PART B: The hero holds the items in the wrong hands.
        Swap them in ONE line, with NO extra/temporary variable.
PART C: The hero goes on an adventure: gains 2 levels and spends 30 gold
        from the pouch. Print the "after" report, plus how many levels are
        left until the max level (99).

🎯 Final output must be EXACTLY:

Mira is level 3
Gold in pouch: 120 | Gold in bank: 45 | Total: 165
Left hand: Healing Potion | Right hand: Rusty Sword
--- after the adventure ---
Mira is level 5
Gold in pouch: 90 | Gold in bank: 45 | Total: 135
Left hand: Rusty Sword | Right hand: Healing Potion
Levels until max: 94

📜 Rules:
  1. No single-letter or vague names. snake_case for variables,
     UPPER_CASE for the max level (it's a constant).
  2. No hard-coded numbers inside print() calls. Use variables.
  3. The swap must be ONE line with NO temporary variable.
  4. Use += and -= for leveling up and spending gold.
  5. Never reuse a built-in name (sum, max, print, ...).

⚠️ Trap warning: look closely at the "Total" in the after report... 🏷️

Run:  python3 q1_2_rename_the_mess.py      Then tell your tutor: check
"""

# ✍️ Parts B and C go below
MAX_LEVEL = 99
hero_name = "Mira"
level = 3
pouch_gold = 120
bank_gold = 45
total = pouch_gold + bank_gold
left_hand_item = "Healing Potion"
right_hand_item = "Rusty Sword"

print(hero_name, "is level", level)
print("Gold in pouch:", pouch_gold, "| Gold in bank:", bank_gold, "| Total:", total)
print("Left hand:", left_hand_item, "| Right hand:", right_hand_item)
print("--- after the adventure ---")

level += 2
pouch_gold -= 30
total = pouch_gold + bank_gold
left_hand_item, right_hand_item = right_hand_item, left_hand_item

print(hero_name, "is level", level)
print("Gold in pouch:", pouch_gold, "| Gold in bank:", bank_gold, "| Total:", total)
print("Left hand:", left_hand_item, "| Right hand:", right_hand_item)
print("Levels until max:", MAX_LEVEL - level)