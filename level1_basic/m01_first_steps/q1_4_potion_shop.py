"""
🛠️ Quest 1.4 Exercise: The Potion Shop Checkout 🧪💰

Build a checkout that ASKS the customer for their details and prints a receipt.

🎯 Example run (the user typed: Mira, 3, 2.5):

🧪 Welcome to the Potion Shop!
Your name? Mira
How many potions? 3
Price per potion? 2.5
------------------------------
Customer: Mira
Potions: 3 x 2.5 = 7.5 gold
You pay (whole coins only): 7 gold
Receipt code: Mira-3-7
------------------------------

📜 Rules:
  1. Use input() with EXACTLY these prompts (note the space after "?"):
     "Your name? "   "How many potions? "   "Price per potion? "
  2. Convert the potion count to int and the price to float right away.
  3. "whole coins only" = the total with the decimals CUT OFF (not rounded).
  4. The receipt code (name-count-coins) must be built as ONE string,
     glued together with + . No commas inside that print().
  5. No hard-coded answers! 🕵️ Your tutor will test this with SECRET customers,
     so it must work for any name, count and price.
  6. Both borders are 30 dashes. Don't type them by hand.

⭐ Side quest: run it and type  three  as the potion count.
   Write the error NAME in a comment at the bottom, and explain in your own
   words WHY it happened.

Run:  python3 q1_4_potion_shop.py      Then tell your tutor: check
"""

# ✍️ Write your code below
print("🧪 Welcome to the Potion Shop!")
customer_name = input("Your name? ")
potions = int(input("How many potions? "))
price = float(input("Price per potion? "))
coins = potions * price
print("-" * 30)
print("Customer:", customer_name)
print(f"Potions: {potions} x {price} = {coins} gold")
print(f"You pay (whole coins only): {int(coins)} gold")
code = customer_name + "-" + str(potions) + "-" + str(int(coins))
print("Receipt code:", code)
print("-" * 30)

# ValueEror: As we are taking the input and converting it into int() in the same statement so it throw this error as "three" can't be converted as int("three") with int("3") it's valid argument for convertion