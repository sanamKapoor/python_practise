"""
⚔️ MODULE 3 BOSS: The Crossroads 🪧

A choose-your-own-adventure! The player picks an item and a path, faces
ONE challenge, and reaches one of 3 endings. 🎭

🎯 Example run (the user typed: Mira, sword, forest, fight):

🪧 THE CROSSROADS 🪧
Your name: Mira
Pick an item (sword/rope/lantern): sword
==============================
Welcome, Mira! 🎒 You carry: sword
❤️ HP: 100 | 💰 Gold: 50
==============================
Choose a path (forest/mountain/river): forest
🌲 You enter the dark forest...
🐺 A wolf blocks the path! (fight/sneak): fight
⚔️ You defeat the wolf and find its stolen gold!
==============================
❤️ HP: 90 | 💰 Gold: 150
👑 ENDING: The Treasure Hunter
==============================

🎒 SETUP
  - Everyone starts with 100 HP and 50 gold.
  - Empty name → "Wanderer".
  - Item: sword, rope or lantern (any case). Anything else → "nothing".
  - Path: forest, mountain or river, or just f / m / r (any case, extra spaces OK).
    Anything else → print  🤷 You can't decide... and wander into the forest.
    and continue as if they chose the forest.
  - All answers are case-insensitive and may have extra spaces.

🗺️ THE PATHS (intro line → challenge prompt)
  forest:    🌲 You enter the dark forest...
             🐺 A wolf blocks the path! (fight/sneak):
  mountain:  ⛰️ You head up into the mountains...
             🧗 A steep cliff! (climb/around):
  river:     🏞️ You follow the river...
             🌊 A wide river! (swim/bridge):

⚡ WHAT HAPPENS                                                     HP     Gold
  forest  fight  with sword   ⚔️ You defeat the wolf and find its stolen gold!     -10   +100
          fight  otherwise    🩸 Bare hands against a wolf... bad idea.            -100
          sneak               🤫 You sneak past the wolf.
  mountain climb with rope    🪢 Your rope gets you to an eagle's nest full of gold!       +100
          climb  otherwise    🪨 You slip and fall...                               -100
          around              🚶 The long way around. You find a few coins.                +30
  river   swim   with sword   🗡️ Your heavy sword drags you under...                -100
          swim   otherwise    🏊 You swim across and find pearls!                          +30
          bridge with lantern 🔦 Your lantern scares off the bridge troll. He drops his treasure!   +100
          bridge otherwise    🧌 The bridge troll makes you pay a toll.                    -30
  ANY path, any other answer  😱 You freeze in fear and get hurt!                 -40

🎭 THE 3 ENDINGS (after the final HP/Gold line)
  - HP is 0 or less               →  💀 ENDING: The Fallen Hero
  - Gold is 150 or more           →  👑 ENDING: The Treasure Hunter
  - Anything else                 →  🌅 ENDING: The Peaceful Wanderer
  (A hero who is dead AND rich is still... dead. 💀 Think about the order!)

📜 Rules:
  1. All prompts must match EXACTLY. (The challenge prompt depends on the path!)
  2. Use match-case for the item, the path (with its aliases) and the
     challenge answers. 🧩
  3. The endings come from ONE if/elif/else chain. Above it, write a
     comment explaining WHY your order is correct. 📋
  4. 🔢 Constants for EVERY number: start HP, start gold, the hits, the loot,
     the treasure goal. Then put your finger on every digit. 👆
     (Hint: the table only uses a few DIFFERENT amounts. Fewer constants!)
  5. 🌗 Use truthiness for the empty name and "nothing", and at least TWO
     conditional expressions.
  6. 🔁 The freeze message and the "=" border are used many times:
     store each one ONCE.
  7. 🧹 Exactly 4 spaces per indent level. No one-line `if x: print()`.
  8. 🕵️ Secret travelers will walk EVERY row of the table, use aliases,
     mixed case, empty names, unknown items, unknown paths and unknown answers.

⭐ Side quest: a SECRET 4th ending! If the player sneaks past the wolf
   while carrying the lantern, print this right after the sneak line:
        🔦 Your lantern lights up a hidden cave!
   ...and the ending becomes:
        🗺️ SECRET ENDING: The Explorer

Run:  python3 boss_crossroads.py      Then tell your tutor: check
"""

# ✍️ Write your code below
START_HP = 100
START_GOLD = 50
ITEMS = ["sword", "rope", "lantern"]
PATH = ["forest", "mountain", "river", "f", "m", "r"]
UNKNOW_PATH = PATH[0]
FEAR_HURT = 40
LEAST_HURT = 10
MAX_HURT = 100
LOOT_GOLD = 100
LEAST_GOLD = 30
WINNING_GOLD = 150
MIN_ALIVE_HP = 0
BORDER = "=" * 30
FREEZ_MESSAGE = "😱 You freeze in fear and get hurt!"

print("🪧 THE CROSSROADS 🪧")
name = input("Your name: ").strip()
item = input("Pick an item (sword/rope/lantern): ").strip().lower()
print(BORDER)
print(f"Welcome, {" ".join(name.title().split()) if name else 'Wanderer'}! 🎒 You carry: {item if item and item in ITEMS else "nothing"}")
print(f"❤️ HP: {START_HP} | 💰 Gold: {START_GOLD}")
print(BORDER)
path = input("Choose a path (forest/mountain/river): ").strip().lower()

if path not in PATH:
    print("🤷 You can't decide... and wander into the forest.")
    path = UNKNOW_PATH

hp = START_HP
gold = START_GOLD
answer = ""
match path:
    case "f" | "forest":
        print("🌲 You enter the dark forest...")
        answer = input("🐺 A wolf blocks the path! (fight/sneak): ").strip().lower()
        match answer:
            case "fight":
                if item == "sword":
                    print("⚔️ You defeat the wolf and find its stolen gold!")
                    hp -= LEAST_HURT
                    gold += LOOT_GOLD
                else:
                    print("🩸 Bare hands against a wolf... bad idea.")
                    hp -= MAX_HURT
            case "sneak":
                print(f"🤫 You sneak past the wolf.{'\n🔦 Your lantern lights up a hidden cave!' if item == 'lantern' else ''}")
            case _:
                print(FREEZ_MESSAGE)
                hp -= FEAR_HURT
    case "m" | "mountain":
        print("⛰️ You head up into the mountains...")
        answer = input("🧗 A steep cliff! (climb/around): ").strip().lower()
        match answer:
            case "climb":
                if item == "rope":
                    print("🪢 Your rope gets you to an eagle's nest full of gold!")
                    gold += LOOT_GOLD
                else:
                    print("🪨 You slip and fall...")
                    hp -= MAX_HURT
            case "around":
                print("🚶 The long way around. You find a few coins.")
                gold += LEAST_GOLD
            case _:
                print(FREEZ_MESSAGE)
                hp -= FEAR_HURT
    case "r" | "river":
        print("🏞️ You follow the river...")
        answer = input("🌊 A wide river! (swim/bridge): ").strip().lower()
        match answer:
            case "swim":
                if item == "sword":
                    print("🗡️ Your heavy sword drags you under...")
                    hp -= MAX_HURT
                else:
                    print("🏊 You swim across and find pearls!")
                    gold += LEAST_GOLD
            case "bridge":
                if item == "lantern":
                    print("🔦 Your lantern scares off the bridge troll. He drops his treasure!")
                    gold += LOOT_GOLD
                else:
                    print("🧌 The bridge troll makes you pay a toll.")
                    gold -= LEAST_GOLD
            case _:
                print(FREEZ_MESSAGE)
                hp -= FEAR_HURT

print(BORDER)
print(f"❤️ HP: {hp} | 💰 Gold: {gold}")

# SECRET ENDING should be the first case as per it's higher priority and saperation from HP and GOLD dependancy
# The Fallen Hero ending first as per rule "A hero who is dead AND rich is still... dead"
if (path == 'forest' or path == "f") and  answer == "sneak" and item == "lantern":
    print("🗺️ SECRET ENDING: The Explorer")
elif hp <= MIN_ALIVE_HP:
    print("💀 ENDING: The Fallen Hero")
elif gold >= WINNING_GOLD:
    print("👑 ENDING: The Treasure Hunter")
else:
    print("🌅 ENDING: The Peaceful Wanderer")
print(BORDER)
