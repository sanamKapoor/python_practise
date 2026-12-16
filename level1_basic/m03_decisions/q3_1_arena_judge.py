"""
🛠️ Quest 3.1 Exercise: The Arena Judge ⚔️

Fighters step into the arena and choose an enemy. You're the judge:
work out the damage and announce the result.

🎯 Example run (the user typed: Mira, 45, " Troll ", YES):

⚔️ THE ARENA ⚔️
Fighter name: Mira
Attack power: 45
Enemy (goblin/troll/dragon):  Troll
Lucky charm? (yes/no): YES
==============================
Mira vs TROLL (80 HP)
🍀 Lucky charm! Damage doubled.
Damage dealt: 90
Result: 🏆 Victory!
Gold earned: 50
==============================

📜 The arena's laws:
  - Enemies:   goblin = 30 HP, 10 gold  |  troll = 80 HP, 50 gold
               dragon = 200 HP, 500 gold
  - The enemy is always one of these three, but it may be typed in ANY
    case with extra spaces around it.
  - Lucky charm: "yes" or "y" (in any case, maybe with spaces) means
    lucky. Anything else means not lucky.
  - A lucky charm DOUBLES the damage, and the 🍀 line is printed.
    Without the charm, there is no 🍀 line at all.
  - Result (choose exactly ONE):
      damage at least 2× the enemy's HP  →  💥 OVERKILL!     (gold × 2)
      damage at least the enemy's HP     →  🏆 Victory!      (gold)
      damage at least HALF the HP        →  😰 Retreat! The enemy is wounded.   (0 gold)
      anything less                      →  💀 Defeated...   (0 gold)
  - If the damage EXACTLY equals the enemy's HP, ALSO print this line
    right after the Result line:
      😅 Phew! Exactly enough!

📜 Rules:
  1. The 4 prompts must match EXACTLY.
  2. Store every HP and gold value as a CONSTANT. No magic numbers! 🔢
  3. Clean the enemy and the charm answers ONCE, right after input.
  4. The Result must come from ONE if/elif/else chain. Think about the ORDER!
  5. Watch out for the Quiz Q4 trap when checking "yes" or "y". 🪤
  6. 🕵️ Secret fighters will test EXACT boundaries: damage exactly 2× HP,
     exactly HP, exactly half HP... and every enemy, charm or no charm.

⭐ Side quest: AFTER the final border, recommend the STRONGEST enemy this
   fighter could OVERKILL with the same damage:
      Next challenge: GOBLIN
   If they couldn't overkill even a goblin:
      Next challenge: Train more first! 🏋️

Run:  python3 q3_1_arena_judge.py      Then tell your tutor: check
"""

# ✍️ Write your code below
GOBLIN_HP, GOBLIN_GOLD = 30, 10
TROLL_HP, TROLL_GOLD = 80, 50
DRAGON_HP, DRAGON_GOLD = 200, 500
print("⚔️ THE ARENA ⚔️")
fighter_name = input("Fighter name: ").strip()
power = int(input("Attack power: "))
enemy = input("Enemy (goblin/troll/dragon): ").strip().lower()
lucky_charm = input("Lucky charm? (yes/no): ").strip().lower()
print("=" * 30)
if enemy == 'goblin':
    enemy_hp = GOBLIN_HP
    enemy_gold = GOBLIN_GOLD
elif enemy == 'troll':
    enemy_hp = TROLL_HP
    enemy_gold = TROLL_GOLD
elif enemy == 'dragon':
    enemy_hp = DRAGON_HP
    enemy_gold = DRAGON_GOLD
print(f"{fighter_name.title()} vs {enemy.upper()} ({enemy_hp} HP)")
if lucky_charm == "yes" or lucky_charm == "y":
    power *= 2
    print("🍀 Lucky charm! Damage doubled.")
print(f"Damage dealt: {power}")
if power >= 2 * enemy_hp:
    result = '💥 OVERKILL!'
    gold = enemy_gold * 2
elif power >= enemy_hp:
    result = '🏆 Victory!'
    gold = enemy_gold
elif power >= enemy_hp / 2:
    result = '😰 Retreat! The enemy is wounded.'
    gold = 0
else:
    result = '💀 Defeated...'
    gold = 0
print(f"Result: {result}")
if power == enemy_hp:
    print("😅 Phew! Exactly enough!")
print(f"Gold earned: {gold}")
print("=" * 30)
if power >= 2 * DRAGON_HP:
    next_challenge = "DRAGON"
elif power >= 2 * TROLL_HP:
    next_challenge = "TROLL"
elif power >= 2 * GOBLIN_HP:
    next_challenge = "GOBLIN"
else:
    next_challenge = "Train more first! 🏋️"
print(f"Next challenge: {next_challenge}")