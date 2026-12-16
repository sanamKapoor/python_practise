"""
🛠️ Quest 3.2 Exercise: The Dragon's Hoard 🐉💰

A sleeping dragon guards a vault holding 1000 coins. Adventurers come
to try their luck. Only those with the key AND a high enough level may
enter... and the greedy ones might wake the dragon.

🎯 Example run (the user typed: Mira, yes, 7, 250):

🏦 THE DRAGON'S HOARD 🏦
Name: Mira
Do you have the key? (yes/no): yes
Your level: 7
Coins to take: 250
==============================
Welcome, Mira!
🔓 The vault opens...
💰 You take 250 coins.
Coins left in the hoard: 750
==============================

📜 The vault's laws (the 4 questions are ALWAYS asked):
  - Empty name → greet them as "Stranger".
  - No key ("yes" or "y" in any case means yes) → print only:
        🗝️ No key, no entry.
  - Key, but level below 5 → print only:
        🔒 The vault stays shut. You need 3 more levels.
    (and "1 more level" when they're just 1 short!)
  - Key AND level 5 or more → "🔓 The vault opens..." and then:
      * Coins left EMPTY (just Enter) or 0 →
            👀 Just looking? You take nothing.
      * Otherwise they take what they asked for, but never more than
        the hoard has:   💰 You take 250 coins.   ("1 coin." for one!)
      * Then:   Coins left in the hoard: 750
      * If the hoard is now empty, ALSO print:
            🐉 You emptied the hoard! The dragon wakes up...
  - Coins are never negative.

📜 Rules:
  1. The 4 prompts must match EXACTLY.
  2. "Stranger": use TRUTHINESS. No == "" anywhere in your code! 🌗
  3. An empty coins answer must NOT crash int(). Turn it into 0 with
     a CONDITIONAL EXPRESSION (x if ... else y). ⚡
  4. coin/coins and level/levels: use conditional expressions too.
  5. Use NESTED ifs: the key check on the outside, the level check inside.
  6. Constants: VAULT_LEVEL = 5, HOARD = 1000. No magic numbers! 🔢
     (Your weak spot: check EVERY number in your code. 👀)
  7. 🕵️ Secret adventurers: empty name, empty coins, 0 coins, exactly
     1 coin, 1 level short, exactly level 5, asking for MORE than the
     hoard, and asking for EXACTLY the hoard.

⭐ Side quest: a sneaky adventurer types only SPACES as their name ("   ").
   Your program probably says "Welcome,    !" 🤔 Why is "   " truthy?
   Make it say "Welcome, Stranger!" too.

Run:  python3 q3_2_dragons_hoard.py      Then tell your tutor: check
"""

# ✍️ Write your code below
VAULT_LEVEL = 5 
HOARD = 1000
print("🏦 THE DRAGON'S HOARD 🏦")
name = input("Name: ").strip()
have_key = input("Do you have the key? (yes/no): ").strip()
level = input("Your level: ").strip()
coins = input("Coins to take: ").strip()
print("=" * 30)
print(f"Welcome, {"Stranger" if not name else " ".join(name.title().split())}!")
level = int(level) if level else 0
coins = int(coins) if coins else 0
coins_left = HOARD - coins
if have_key.lower() in ["yes", "y"]:
    if level >= VAULT_LEVEL:
         print("🔓 The vault opens...")
         if not coins:
              print("👀 Just looking? You take nothing.")
         else: 
              print(f"💰 You take {coins if coins <= HOARD else HOARD} coin{'s' if coins > 1 else ''}.")
         print(f"Coins left in the hoard: {coins_left if coins_left > 0 else 0}")
         if coins_left <= 0: print("🐉 You emptied the hoard! The dragon wakes up...")
    else:
         level_required = VAULT_LEVEL - level
         print(f"🔒 The vault stays shut. You need {level_required} more level{'s' if level_required > 1 else ''}.")
else:
    print("🗝️ No key, no entry.")
print("=" * 30)
