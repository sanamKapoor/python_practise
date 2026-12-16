"""
⚔️ MODULE 2 BOSS: The Receipt Printer 🧾

The Golden Goblet tavern's receipt printer broke. 🍺 Build a new one!
The barkeep types 3 orders and a tip, and your program prints a receipt
where every column lines up perfectly.

🎯 Example run (the barkeep typed the 4 lines after the prompts):

🧾 THE GOLDEN GOBLET 🧾
Item 1 (name, price, qty): health potion, 4.5, 3
Item 2 (name, price, qty): Elven Bread,12,1
Item 3 (name, price, qty):   rope  , 0.75 , 10
Tip %: 15

======== THE GOLDEN GOBLET =========
Item                  Qty      Total
------------------------------------
Health Potion           3      13.50
Elven Bread             1      12.00
Rope                   10       7.50
------------------------------------
Subtotal                       33.00
Tax (8%)                        2.64
Tip (15%)                       4.95
====================================
TOTAL                          40.59
====================================
       Thank you, come again!

📐 The receipt's measurements:
  - The whole receipt is 36 characters wide.
  - Item rows:     name column 20 (left)  |  qty column 5 (right)  |  money column 11 (right)
  - Summary rows:  label column 25 (left)                          |  money column 11 (right)
    (Hmm... 25 = 20 + 5. Coincidence? 🤔)
  - "Thank you, come again!" is CENTERED in the 36.

🧮 The tavern's math:
  - Line total = price × qty
  - Subtotal = the 3 line totals added up
  - Tax = 8% of the subtotal
  - Tip = the tip % of the SUBTOTAL (not of subtotal + tax)
  - TOTAL = subtotal + tax + tip
  - Calculate with full precision. Round ONLY when displaying (2 decimals).

📜 Rules:
  1. The 4 prompts must match EXACTLY.
  2. Each order is typed on ONE line as  name, price, qty  and you must
     pull it apart yourself. Expect messy spaces anywhere! 🧹
  3. Item names: Title Case, exactly one space between words (like Quest 2.4).
  4. No if, no loops. (Yes, 3 items means some repetition. That's fine
     for now. Module 4 will fix it. 🔁)
  5. Constants: TAX_RATE = 0.08, the receipt width, and the column widths.
     Every border, column and centered line uses them. No hand-typed
     spaces for alignment, no hand-typed borders.
  6. The "8%" in "Tax (8%)" must come FROM TAX_RATE. If the tavern
     changes TAX_RATE to 0.1, the label must say "Tax (10%)" by itself.
  7. Money shows 2 decimals AND thousands separators (1,234.50).
  8. At least 3 comments that explain WHY, not what.
  9. 🕵️ Secret customers: very expensive orders, 0% tip, messy spacing,
     prices with no decimals, and multi-word item names.

⚠️ Two warnings from the barkeep:
  - Width is the TOTAL width of a column, not the gap you add. 📐
  - If you find yourself typing the same number twice... you know what to do. 🔁

⭐ Side quest: AFTER the "Thank you" line, print the total number of items
   bought and the average price per item (subtotal ÷ items), 2 decimals:
      Items bought: 14 | Avg per item: 2.36

Run:  python3 boss_receipt_printer.py      Then tell your tutor: check
"""

# ✍️ Write your code below
TAX_RATE = 0.08
ITEM_SPACE = 20
QTY_SPACE = 5
TOTAL_SPACE = 11
WIDTH = ITEM_SPACE + QTY_SPACE + TOTAL_SPACE # It's calculated so that the receipt has unified width
SUMMARY_SPACE = ITEM_SPACE + QTY_SPACE
print("🧾 THE GOLDEN GOBLET 🧾")
item_1 = input("Item 1 (name, price, qty): ").strip().split(',')
item_2 = input("Item 2 (name, price, qty): ").strip().split(',')
item_3 = input("Item 3 (name, price, qty): ").strip().split(',')
tip = int(input("Tip %: "))
print(f"\n{' THE GOLDEN GOBLET ':=^{WIDTH}}")
print(f"{'Item':<{ITEM_SPACE}}{'Qty':>{QTY_SPACE}}{'Total':>{TOTAL_SPACE}}")
print('-' * WIDTH)
item_1_total = int(item_1[2].strip()) * float(item_1[1].strip()) # strip before converting so that converstion function gets accurate value
item_2_total = int(item_2[2].strip()) * float(item_2[1].strip()) 
item_3_total = int(item_3[2].strip()) * float(item_3[1].strip())
item_1_qty = item_1[2].strip()
item_2_qty = item_2[2].strip()
item_3_qty = item_3[2].strip()
print(f"{" ".join(item_1[0].title().split()):<{ITEM_SPACE}}{item_1_qty:>{QTY_SPACE}}{item_1_total:>{TOTAL_SPACE},.2f}")
print(f"{" ".join(item_2[0].title().split()):<{ITEM_SPACE}}{item_2_qty:>{QTY_SPACE}}{item_2_total:>{TOTAL_SPACE},.2f}")
print(f"{" ".join(item_3[0].title().split()):<{ITEM_SPACE}}{item_3_qty:>{QTY_SPACE}}{item_3_total:>{TOTAL_SPACE},.2f}")
print('-' * WIDTH)
tip_label = f"Tip ({tip}%)"
sub_total = item_1_total + item_2_total + item_3_total
tax = sub_total * TAX_RATE
tip_cal = sub_total * tip / 100 # tip always apply on sub_total not with tax
print(f"{'Subtotal':<{SUMMARY_SPACE}}{sub_total:>{TOTAL_SPACE},.2f}")
print(f"{f'Tax ({TAX_RATE:.0%})':<{SUMMARY_SPACE}}{tax:>{TOTAL_SPACE},.2f}")
print(f"{tip_label:<{SUMMARY_SPACE}}{tip_cal:>{TOTAL_SPACE},.2f}")
print('=' * WIDTH)
print(f"{'TOTAL':<{SUMMARY_SPACE}}{sub_total + tax + tip_cal:>{TOTAL_SPACE},.2f}")
print('=' * WIDTH)
print(f"{'Thank you, come again!': ^{WIDTH}}")
items = int(item_1_qty) + int(item_2_qty) + int(item_3_qty)
avg_per_item = round((sub_total / items), 2)
print(f"Items bought: {items} | Avg per item: {avg_per_item}")