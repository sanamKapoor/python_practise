"""
🛠️ Quest 4.1 Exercise: The Treasure Counter 💰

You're packing loot into a bag with a weight limit. Keep packing until
you say "done", or until the bag is EXACTLY full.

🎯 Example run (the user typed: 100, 30, abc, 80, 70):

💰 THE TREASURE COUNTER 💰
Bag capacity: 100
Loot #1 (weight or 'done'): 30
  🎒 Packed! Bag: 30/100
Loot #2 (weight or 'done'): abc
  ❓ Enter a positive whole number or 'done'.
Loot #2 (weight or 'done'): 80
  🚫 Too heavy! Only 70 space left. Skipped.
Loot #2 (weight or 'done'): 70
  🎒 Packed! Bag: 100/100
  🎉 The bag is FULL!
==============================
Items packed: 2
Total weight: 100/100
==============================

📜 How the counter works:
  - Bag capacity: keep asking until the user types a POSITIVE whole
    number (1 or more). After each bad answer print:
        ❓ Enter a positive whole number.
  - Loot #N: N is the number of items PACKED so far + 1. It does NOT go
    up after a bad answer or a skipped item (look at the example!).
  - The loot answer can be:
      * "done" (any case, extra spaces OK) → stop asking
      * a positive whole number that fits  → 🎒 Packed! Bag: total/capacity
      * a positive whole number too heavy  → 🚫 Too heavy! Only X space left. Skipped.
      * ANYTHING else (abc, 0, -5, empty)  → ❓ Enter a positive whole number or 'done'.
  - If the bag becomes EXACTLY full, print  🎉 The bag is FULL!  and stop
    asking immediately.
  - The 3 messages under a prompt start with 2 spaces.

📜 Rules:
  1. The prompts must match EXACTLY (including the changing #N).
  2. Use a while loop to validate the capacity, and a `while True` loop
     with `break` for the packing.
  3. NEVER crash: check the text BEFORE calling int(). (.isdigit() 😉)
  4. Use a counter (items packed) and an accumulator (total weight).
  5. 🔢 No magic numbers. 🔁 The border and repeated messages are stored ONCE.
  6. 🧹 4 spaces per level. Use Ctrl+] / Ctrl+[ !
  7. 🕵️ Secret packers: bad capacities (several in a row!), "DONE" right
     away, too-heavy items, filling the bag exactly, 0 as a weight...

⭐ Side quest: AFTER the final border, print the heaviest item packed:
        Heaviest item: 70
   or, if nothing was packed:
        Heaviest item: none
   (Hint: keep track of "the biggest so far" while you loop. 🏔️)

Run:  python3 q4_1_treasure_counter.py      Then tell your tutor: check
"""

# ✍️ Write your code below
beg_item = 1
total = 0
heaviest_item = 0
NON_POSITIVE_NUM_WARNING = "❓ Enter a positive whole number"
BORDER = "=" * 30

print("💰 THE TREASURE COUNTER 💰")
beg_capacity = input("Bag capacity: ").strip()
while not beg_capacity.isdigit() or not int(beg_capacity):
  print(f"  {NON_POSITIVE_NUM_WARNING}.")
  beg_capacity = input("Bag capacity: ").strip()

beg_capacity = int(beg_capacity)
while total <= beg_capacity:
  weight = input(f"Loot #{beg_item} (weight or 'done'): ").strip()
  if weight.lower() == 'done':
    break
  elif not weight.isdigit() or not int(weight):
    print(f"  {NON_POSITIVE_NUM_WARNING} or 'done'.")
  else:
    weight = int(weight)
    temp_total = total + weight
    if temp_total > beg_capacity:
      print(f"  🚫 Too heavy! Only {beg_capacity - total} space left. Skipped.")
    else:
      heaviest_item = weight if weight > heaviest_item else heaviest_item
      beg_item += 1
      total += weight
      print(f"  🎒 Packed! Bag: {total}/{beg_capacity}")
    if total == beg_capacity:
      print("  🎉 The bag is FULL!")
      break

print(BORDER)
print(f"Items packed: {beg_item - 1}")
print(f"Total weight: {total}/{beg_capacity}")
print(BORDER)
print(f"Heaviest item: {heaviest_item if heaviest_item else 'none'}")
