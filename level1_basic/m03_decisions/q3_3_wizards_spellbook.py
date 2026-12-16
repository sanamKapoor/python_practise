"""
🛠️ Quest 3.3 Exercise: The Wizard's Spellbook 🪄

An old spellbook that understands commands. The apprentice says how much
mana they have, then types ONE command. The book reacts.

🎯 Example run (the user typed: 40, cast fire on goblin):

🪄 THE WIZARD'S SPELLBOOK 🪄
Your mana: 40
Command: cast fire on goblin
==============================
🔥 Fireball hits the goblin!
🔮 Mana left: 10
==============================

📜 Commands the book understands (in ANY case, with any extra spaces):

  cast <spell>               → the target is "nearest enemy"
  cast <spell> on <target>   → the target is <target>
  mana                       → 🔮 Mana: 40
  help   or   ?              → 📖 Commands: cast <spell> [on <target>], mana, help, quit
  quit   or   exit           → 👋 The spellbook closes.
  (nothing at all)           → 🤐 Say something, apprentice!
  anything else              → ❓ Unknown command: dance wildly
                               (what they typed: lowercase, single spaces)

📜 The spells:
  fire  or  fireball  →  🔥 Fireball       costs 30 mana
  ice                 →  ❄️ Ice Shard      costs 20 mana
  heal                →  💚 Healing Light  costs 25 mana

  When a spell is cast, exactly ONE of these happens:
    - Unknown spell   →  💨 The spell fizzles. Unknown spell: lightning
    - Too little mana →  😵 Not enough mana! Ice Shard needs 20, you have 10.
    - Otherwise       →  ❄️ Ice Shard hits the troll!
                         🔮 Mana left: 0

📜 Rules:
  1. The 2 prompts must match EXACTLY.
  2. Use match-case on the command's WORDS (think .split()) to tell the
     commands apart. Capture <spell> and <target> with the patterns.
  3. Use a SECOND match-case to look up the spell's name, emoji and cost.
  4. 🔁 The mana check and the "hits the..." lines are written ONCE, not
     once per spell! (How can the spell lookup hand its details over to
     shared code below it? 🤔)
  5. 🔢 No magic numbers: every cost is a constant. (Scan EVERY number! 👀)
  6. 📋 BEFORE you code: write your case table as a comment at the top
     (every kind of input → what should happen). Your recent weak spot!
  7. 🕵️ Secret apprentices: every command, aliases, UPPER CASE, extra
     spaces, empty input, exactly enough mana, unknown spells, and
     commands with the wrong shape (like "cast fire at goblin").

⭐ Side quest: a SECRET command. If the apprentice types  abracadabra  AND
   has at least 100 mana, print:
        ✨ You summon a golden dragon!
   With less mana it's just an unknown command. Use a GUARD on the case. 🛡️

Run:  python3 q3_3_wizards_spellbook.py      Then tell your tutor: check
"""

# ✍️ Write your code below

# mana = anything, command = "" -> 🤐 Say something, apprentice!
# mana = anything, command = "  sdfdsf  xcxcx  " -> ❓ Unknown command: sdfdsf xcxcx
# mana = anything, command = "?" -> 📖 Commands: cast <fire, fireball, ice, heal> [on <target>], mana, help, quit
# mana = anything, command = "help" -> 📖 Commands: cast <fire, fireball, ice, heal> [on <target>], mana, help, quit
# mana = anything, command = "quit" -> 👋 The spellbook closes.
# mana = anything, command = "exit" -> 👋 The spellbook closes.
# mana = number_value, command = "mana" -> 🔮 Mana: number_value
# mana = atleast 20, command = "cast <anything>" -> ❓ Unknown command: cast <anything>, 💨 The spell fizzles. Unknown spell: <anything>
# mana = less then 20 value, command = "cast <anything>" -> ❓ Unknown command: cast <anything>, 💨 The spell fizzles. Unknown spell: <anything>, 😵 Not enough mana! Ice Shard needs 20, you have <mana value>
# mana = atleast 20, command = "cast <anything_1> on <anything_2>" -> ❓ Unknown command: <command>, 💨 The spell fizzles. Unknown spell: <anything_1>
# mana = less then 20 value, command = "cast <anything_1> on <anything_2>" -> Unknown command: <command>, 💨 The spell fizzles. Unknown spell: <anything_1>, 😵 Not enough mana! Ice Shard needs 20, you have <mana value>
# mana = atleast 20, command = "cast <valid spell among ['fire', 'fireball', 'ice', 'heal']>" -> "<emoji as per spell> hits the nearest enemy!", 🔮 Mana left: left _mana
# mana = atleast 20, command = "cast <valid spell among ['fire', 'fireball', 'ice', 'heal'] on <target>" -> "<emoji as per spell> hits the <target>!", 🔮 Mana left: left _mana
# mana = less than 20, command = "cast <valid spell among ['fire', 'fireball', 'ice', 'heal'] on <target>" -> 😵 Not enough mana! Ice Shard needs 20, you have <mana value>.

FIRE_COST = 30
ICE_COST = 20
HEAL_COST = 25
ATMOST_MANA = 100
SPELLS = ['fire', 'fireball', 'ice', 'heal']
print("🪄 THE WIZARD'S SPELLBOOK 🪄")
mana = input("Your mana: ").strip()
command = input("Command: ").strip()
print("=" * 30)
mana = int(mana) if mana else 0
words = command.lower().split()
spell = target = None
match words:
    case ["cast", spell, "on", target]:
         spell = spell
         target = target
    case ["cast", spell]:
        spell = spell
        target = "nearest enemy"
    case ["mana"]:
        print(f"🔮 Mana: {mana}")
    case ["help"] | ["?"]:
        print(f"📖 Commands: cast <spell> [on <target>], mana, help, quit")
    case ["quit"] | ["exit"]:
        print("👋 The spellbook closes.")
    case []:
        print("🤐 Say something, apprentice!")
    case _:
        if words[0] == "abracadabra" and mana >= ATMOST_MANA: print("✨ You summon a golden dragon!")
        else: print(f"❓ Unknown command: {" ".join(command.lower().split())}")

emoji = ""
title = ""
comparison_spell = 0
mana_left = mana

if spell:
   match spell:
      case "fire" | "fireball":
         emoji = "🔥"
         title = "Fireball"
         comparison_spell = FIRE_COST
      case "ice":
         emoji = "❄️"
         title = "Ice Shard"
         comparison_spell = ICE_COST
      case "heal":
         emoji = "💚"
         title = "Healing Light"
         comparison_spell = HEAL_COST
      case _:
         print(f"💨 The spell fizzles. Unknown spell: {spell}")

   mana_left = mana - comparison_spell if mana >= comparison_spell else 0
   if comparison_spell and mana < comparison_spell: print(f"😵 Not enough mana! {title} needs {comparison_spell}, you have {mana}.")
   elif(emoji and title): print(f"{emoji} {title} hits the {target}!\n🔮 Mana left: {mana_left}")
print("=" * 30)

