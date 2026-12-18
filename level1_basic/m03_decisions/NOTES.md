# 🔀 Module 3: Decisions: Study Notes

> 🗺️ Level 1: The Village · 2026-12-10 → 2026-12-14

## 🧭 Contents
| Quest | Topic | Exercise |
|---|---|---|
| 3.1 | `if / elif / else` | [q3_1_arena_judge.py](q3_1_arena_judge.py) |
| 3.2 | Truthy/falsy, nested conditions, the conditional expression | [q3_2_dragons_hoard.py](q3_2_dragons_hoard.py) |
| 3.3 | `match-case` pattern matching | [q3_3_wizards_spellbook.py](q3_3_wizards_spellbook.py) |
| ⚔️ Boss | The Crossroads | [boss_crossroads.py](boss_crossroads.py) |

---

## 📖 Quest 3.1: `if / elif / else`

*You leave the Village market and reach a **crossroads** 🪧. Until now, your programs could only say `True` or `False`. From today, they can **act** on it.*

### 1. `if`: run code only when a condition is True
```python
gold = 50
if gold >= 30:
    print("You buy the sword! ⚔️")
    gold = gold - 30
print("Gold left:", gold)      # always runs (it's not inside the if)
```
Three things to remember:
- a **colon** `:` at the end of the `if` line
- the code inside is **indented** with 4 spaces. This indented part is called a **block**.
- the block ends where the indentation ends

⚠️ In Python, **indentation IS the syntax**. Other languages use `{ }`, Python uses spaces:
```python
if gold >= 30:
print("Buy!")        # 💥 IndentationError: expected an indented block
```

### 2. `else`: the other path
```python
if gold >= 30:
    print("You buy the sword! ⚔️")
else:
    print("Not enough gold. 😢")
```
Exactly **one** of the two blocks runs, never both and never neither.

### 3. `elif`: more than two paths
```python
hp = 35
if hp > 70:
    print("💚 Healthy")
elif hp > 30:
    print("💛 Hurt")
elif hp > 0:
    print("❤️ Critical!")
else:
    print("💀 Defeated")
```
🔑 **The golden rule of `elif` chains:** Python checks **from top to bottom**, runs the **first** block whose condition is True, and **skips the rest**.
`hp = 35`: `35 > 70`? No. `35 > 30`? **Yes**, so it prints 💛 Hurt and stops. It never even looks at `hp > 0`.

That's why `elif hp > 30` doesn't need `and hp <= 70`. If you reach that line, you already **know** hp isn't above 70. 🧠

### 4. ⚠️ Order matters!
```python
score = 95
if score >= 50:
    print("Pass")
elif score >= 90:          # 😱 never reached for 95, because >= 50 already caught it!
    print("Excellent")
```
With ranges, **put the most specific (narrowest) condition first**: check `>= 90` before `>= 50`.

### 5. `if`/`elif` vs separate `if`s
```python
# elif chain: at most ONE block runs
if x > 10:   ...
elif x > 5:  ...

# separate ifs: EACH one is checked, so several can run
if x > 10:   ...
if x > 5:    ...
```
Use an **elif chain** for "choose one option". Use **separate `if`s** for independent checks, like "add a bonus if X" and "add a warning if Y".

### 6. 🪤 Classic traps
```python
if gold = 50:           # 💥 SyntaxError. = assigns, == compares
if answer == "yes" or "y":    # 😱 ALWAYS True! (Can you work out why? See Self-test Q4)
```
✅ The correct version: `if answer == "yes" or answer == "y":`

### 7. Use your old tools inside conditions
Everything from Module 2 works here:
```python
if 13 <= age <= 19 and not is_banned:     # chained comparison + logic
if name.strip().lower() == "admin":       # string methods
if "@" in email:                          # in
```
🔁 **Duplicated logic, again!** If a condition is long or used twice, store it once:
```python
is_teen = 13 <= age <= 19
if is_teen:
    ...
```

> 💡 **Why this matters later:**
> - **FastAPI:** `if user is None: raise HTTPException(status_code=404)`. Every endpoint makes decisions like this. 🚪
> - **ML:** `if val_loss < best_loss: save the model` is how training keeps the best version. 🤖

### 💡 Extra: `elif` order with `>=` vs `<=`
From the Arena Judge side quest: in an `elif` chain with `>=`, put the **biggest threshold first**. With `<=` it's the other way round: the **smallest** goes first. You'll use this in every grading, pricing and ranking system you ever write.

### 💡 Extra: magic numbers → named constants 🔢
A number typed straight into the code (like `price * 1.18`) is a **magic number**: the reader has to guess what it means. Is 1.18 tax? A fee? A named constant answers that:
```python
TAX_MULTIPLIER = 1.18
price_with_tax = price * TAX_MULTIPLIER
```
- Names should say exactly what they hold: `price_with_tax` beats `total`, `BONUS_THRESHOLD` beats `BONUS_POINT`, a `1.5` damage factor is a `MULTIPLIER`, not a `frequency`.
- Constants are **UPPER_CASE**. Lowercase names tell the reader *"this might change"*.
- 📏 **Rule of thumb:** *if someone could ask "why this number?", it needs a name.* That applies **everywhere**: in conditions, calculations and f-strings alike. 0 and 1 used for counting almost never need names.
- 👆 Before you say "done", put your finger on **every single digit** in the code. The usual slip is naming the number in the `if` condition and missing the one in the calculation below it.

---

## 📖 Quest 3.2: Truthy/Falsy, Nested Conditions & the Conditional Expression

*Back at the crossroads 🪧, you notice something odd: some paths seem to have a "yes" carved into them even though nobody wrote one. Time to learn how Python judges what counts as true.*

### 1. Truthy and falsy: every value has a "truth" 🌗
`if` doesn't need a real `True` or `False`. It accepts **any** value and asks: *"Does this count as true?"*

The **falsy** values are a short list you should memorise:
```python
False
None
0        0.0          # zero, as int or float
""                    # the EMPTY string
[]   {}   ()          # empty collections (Module 5)
```
**Everything else is truthy.** 🌞 Including some surprises:
```python
bool("0")        # True   it's a non-empty string!
bool(" ")        # True   a space is still a character
bool("False")    # True   (you met this one in Quest 1.4 😉)
bool(-3)         # True   any non-zero number
```
🧪 `bool(x)` shows you how `if` would judge `x`.

### 2. The Pythonic way to check for "empty"
```python
name = input("Name? ")
if name:                     # ✅ Pythonic: "if name has something in it"
    print(f"Hi, {name}!")
else:
    print("You typed nothing!")

if not name:                 # ✅ "if name is empty"
    ...
```
This is the same thing as `if name != "":`, but shorter. You'll see it **everywhere** in real code.

### 3. 🪤 The `or` trap from Quest 3.1: the mystery solved
```python
answer = "no"
if answer == "yes" or "y":
```
Python reads it as `(answer == "yes") or ("y")`:
1. `answer == "yes"` → `False`
2. `False or "y"` → `"y"` (the `or` fallback!)
3. `if "y":` → a non-empty string is **truthy** → the branch ALWAYS runs. 😱

✅ The fixes:
```python
if answer == "yes" or answer == "y":
if answer in ["yes", "y"]:          # cleaner: "is answer one of these?" (a list; more in Module 5)
```

### 4. `None`: check it with `is`
```python
result = None
if result is None:        # ✅ the right way for None
    print("Nothing yet")
```
Use `is None` and `is not None`, not `== None`.

### 5. Nested conditions: an `if` inside an `if` 🪆
```python
if has_ticket:
    if age >= 18:
        print("🍺 Welcome to the tavern")
    else:
        print("🧃 Juice bar is that way")
else:
    print("🎟️ Buy a ticket first")
```
Each level adds **4 more spaces**. The inner `if` only runs when the outer one is True.

💡 **Flatten when you can.** If there's no `else` in between, `and` is often cleaner:
```python
# nested                       # flat (same meaning)
if has_ticket:                 if has_ticket and age >= 18:
    if age >= 18:                  print("🍺")
        print("🍺")
```
Keep nesting **shallow**. More than 2–3 levels gets hard to read. 🧠

### 6. The conditional expression: `if/else` in ONE line ⚡
```python
status = "adult" if age >= 18 else "minor"
#         ↑ value if True       ↑ value if False
```
It produces a **value**, so you can use it anywhere a value fits, even inside f-strings:
```python
print(f"You have {n} coin{'s' if n != 1 else ''}")   # 1 coin / 3 coins
hp_bar = "💚" if hp > 50 else "❤️"
```
⚠️ Use it for **simple choices between two values**. If you need `elif`, or the line gets long, use a normal `if` block.

> 💡 **Why this matters later:**
> - **ML:** `device = "cuda" if torch.cuda.is_available() else "cpu"` is in practically every PyTorch script. 🤖
> - **FastAPI:** `if not items: return []` and `if user is None: raise HTTPException(404)`. 🚪

### 💡 Extra: N outcomes need N branches → list the cases first 📋
The big lesson of the Dragon's Hoard. A conditional expression (`x if cond else y`) can only produce **2** different answers. If the story has **3** situations, it can't cover them all, and every patch just moves the bug to another case.

| Check | 0 coins | 250 coins |
|---|---|---|---|
| 1 | ❌ | ✅ |
| 2 | ✅ | ✅ |
| 3 | ❌ | ✅ |
| 4 | ✅ | ✅ |

That pattern usually means the **structure** is fighting you, not the details. 🎯 The habit:
1. **List the cases in a table first** (one row per situation, one outcome per row), with the numbers worked out by hand.
2. Count the outcomes: **N outcomes → an `if / elif / else` chain with N branches** (or a formula that needs no conditions at all).
3. Then write the code so it follows the table.

| Situation | Coins actually **taken** | Coins **left** |
|---|---|---|
| asks for 0 | 0 | 1000 |
| asks for 250 | 250 | 750 |
| asks for 5000 | 1000 | 0 |

Look at the last two columns: "left" comes from "taken" with **one simple formula and no conditions**. The hard part moves to working out "taken", once. 🔁

✨ Also: prefer variables that are **always truthful**. A variable that holds a "wrong" value for a while (like -4000 coins left) and only becomes right when displayed confuses the next reader.

### 💡 Extra: `"   "` is truthy
A name made only of spaces is a non-empty string, so it's **truthy**: `if name:` lets it through. Clean the input first (`.strip()`), then truthiness works.

---

## 📖 Quest 3.3: `match-case`, Pattern Matching

*Deep in the forest you find a **talking signpost** 🪧🗣️. You give it a command and it answers. For a signpost that understands dozens of commands, `if/elif` gets long and messy. Python has a better tool for this.*

### 1. The problem: long `elif` chains 😩
```python
if cmd == "n" or cmd == "north":
    ...
elif cmd == "s" or cmd == "south":
    ...
elif cmd == "w" or cmd == "west":
    ...
```
Every line repeats `cmd ==`. Python 3.10 added something cleaner.

### 2. `match` / `case` ✨
```python
match cmd:
    case "north":
        print("You walk north 🌲")
    case "south":
        print("You walk south 🏖️")
    case "quit":
        print("Bye! 👋")
    case _:
        print("I don't understand. 🤷")
```
- `match value:` says what you're inspecting.
- Each `case` gives a pattern to compare against.
- `case _:` is the **wildcard**. It matches anything, like `else`. Put it **last**.
- The **first** matching case runs, and then the whole `match` is done.

💡 If you know `switch` from JavaScript or Java: **there's no fall-through** in Python and no `break` is needed. Only one case ever runs.

### 3. Several values in one case: `|` (means "or")
```python
match cmd:
    case "n" | "north":
        print("North 🌲")
    case "s" | "south":
        print("South 🏖️")
    case "q" | "quit" | "exit":
        print("Bye! 👋")
```

### 4. Guards: add an `if` to a case 🛡️
```python
match gold:
    case 0:
        print("Broke 😢")
    case g if g >= 1000:          # "capture the value as g, but only match IF g >= 1000"
        print("Rich! 💰")
    case _:
        print("Getting by")
```

### 5. 🪤 The trap: a bare name catches EVERYTHING
```python
match cmd:
    case quit:            # 😱 this is NOT a comparison with a variable called quit!
        ...
```
A **plain name** in a `case` means *"catch any value and call it `quit`"*, so it matches everything (Python will even complain about the cases after it). In cases, compare with **literal values** like `"quit"`, `0`, `True` or `None`.

### 6. 🔥 The superpower: matching the SHAPE of things
Combine it with `.split()`, and `match` can read whole commands:
```python
words = input("> ").lower().split()     # "take golden_key" → ['take', 'golden_key']

match words:
    case ["look"]:
        print("You look around. 👀")
    case ["go", direction]:                 # exactly 2 words, the first is "go"
        print(f"You walk {direction}.")      #   → direction captures the 2nd word!
    case ["take", item]:
        print(f"You pick up the {item}.")
    case []:
        print("Say something!")             # empty input
    case _:
        print("Huh? 🤷")
```
The pattern has to match **exactly**: the same number of words, with the fixed words in the right places. Names like `direction` **capture** whatever is in that position.

### 7. `match` or `if`?
| Use `match` when... | Use `if/elif` when... |
|---|---|
| comparing **one** value with many **fixed** options | checking **ranges** (`hp > 50`) |
| reading commands or the **shape** of data | combining **different** variables (`has_key and level >= 5`) |

> 💡 **Why this matters later:**
> - **FastAPI / APIs:** matching on the shape of JSON messages, e.g. `case {"type": "login", "user": name}:`. Same idea, with dictionaries (Module 5+). 📨
> - **AI agents and chatbots:** routing commands like `case ["search", query]:` is how simple tool routers start. 🤖

### 💡 Extra: "exactly ONE of these happens" → `if / elif / else`
When a spec says *exactly one* outcome happens, the code must **guarantee** it:
```
if ...: not enough mana
if ...: hits the target
print(mana left)          ← no condition at all, so it ALWAYS runs
```
Independent `if`s plus an unconditional line can run 0, 1, 2 or 3 blocks. And a plain `if/else` after the lookup isn't enough either: `else` means *"in **every** other case"*, so it swallows unknown spells too.

| Situation | Outcome |
|---|---|
| unknown spell | 💨 fizzles |
| known, not enough mana | 😵 |
| known, enough mana | hits + mana left |

**Count the outcomes first. 3 outcomes → `if / elif / else`.** A case table only helps if every row has **one** outcome.

### 💡 Extra: 0 is falsy 🌗 (ask the real question)
```python
emoji = "❄️"
mana_left = 0
print(bool(emoji and mana_left))     # False!
```
With exactly enough mana, nothing is left over, so `mana_left` is `0`, which is **falsy**, and a condition like `if emoji and mana_left:` stays silent. Say the rule in plain words first: *"the spell hits when the spell is **known** and the apprentice has **enough mana**"*. Then make the condition ask **that** question (mana vs cost), not "is there mana left over?".

### 💡 Extra: stop patching symptoms 🛑
Changing one symbol (`<` → `<=`), checking, then changing another usually just moves the bug. Instead, answer in plain words: *Is 20 mana enough for a 20-mana spell? What is the one condition for "not enough"?* Then make the small fix that matches those answers.

### 💡 Extra: hand data down, decide once 🔁
When several cases differ only in their details (name, emoji, cost), let the `match` **look up** those details into variables, and write the shared logic (the mana check, the "hits" line, `mana_left`) **once** below it. The one number the shared code needs from the lookup is the **cost**. If the lookup leaves a variable empty for an unknown spell, that empty value is a ready-made truthiness check.

---

## ⚔️ Boss: The Crossroads → [boss_crossroads.py](boss_crossroads.py)

*Four roads meet at an old signpost. An owl 🦉 watches from the top: "Only those who choose wisely reach the end of the story."*

A **choose-your-own-adventure**: pick an item 🗡️🪢🔦, pick a path 🌲⛰️🏞️, face a challenge, and reach one of **3 endings**. This fight uses everything from Module 3:

| ⚔️ Skill | Where |
|---|---|
| `match-case` + aliases | item, path (`f`/`forest`), challenge answers |
| nested decisions | path → answer → "do they have the right item?" |
| `if/elif/else` **order** | the 3 endings (dead and rich is still dead 💀) |
| truthiness + conditional expressions | "Wanderer", "nothing" |
| constants + store once | every number, the freeze message, the border |

### 💡 Extra: constants (`START_HP`) vs variables (`hp`) 🧠
UPPER_CASE is a **promise** to the reader: *"this value never changes."* HP and gold **do** change during the game, so:
- a **constant** for the starting value (`START_HP`)
- a normal **lowercase variable** that changes (`hp`), which starts as a copy of it

That way `START_HP` still says "100" even after the player gets hurt. 🔁

### 💡 Extra: clean once, then plain truthiness 🌗
Truthiness only works if an **invalid** value has been turned into an **empty** value first. `"banana"` is a non-empty string, so it's truthy. Clean the bad value **once**, right after input (e.g. in a `match` whose wildcard sets it to empty), and then a plain `if item` / `item if item else "nothing"` is enough everywhere. A check like `item and item in ITEMS` is redundant: `item in ITEMS` already does all the work.

### 💡 Extra: "continue as if they chose the forest"
An unknown path prints the 🤷 line **once**, then the rest of the program must behave exactly as for `forest`. Don't copy the whole forest section a second time: after the 🤷 line, make the rest of the program *believe* the player chose the forest. The same idea fixes aliases: if `path` can still hold `"f"`, every later check that expects `"forest"` breaks. Normalize the value once, early.

---

## 🧾 Cheat sheet

```python
if hp > 70:              # top to bottom, FIRST True wins, rest skipped
    ...
elif hp > 30:            # no need for "and hp <= 70"
    ...
else:                    # everything else
    ...
```
| Rule | Remember |
|---|---|
| `>=` thresholds | biggest first (`>= 90` before `>= 50`); with `<=`, smallest first |
| elif chain vs separate `if`s | chain = choose ONE; separate `if`s = independent extras |
| N outcomes | list the cases first (one outcome per row) → N branches |
| `x == "yes" or "y"` | always True ❌ → `x == "yes" or x == "y"` / `x in ["yes", "y"]` |
| Falsy | `False`, `None`, `0`, `0.0`, `""`, `[]`, `{}`, `()`; everything else truthy (`"0"`, `" "`, `"False"`, `-3`) |
| Empty check | `if name:` / `if not name:`; clean once (`.strip()`, invalid → empty), then plain truthiness |
| 0 is falsy | "exactly enough" can be 0 → ask the real question (`mana >= cost`) |
| None | `if x is None:` / `is not None` |
| Constants | `START_HP = 100` never changes; `hp = START_HP` changes. Name every "why this number?" |

```python
status = "adult" if age >= 18 else "minor"     # 2 outcomes only
f"{n} coin{'s' if n != 1 else ''}"

match words:                                   # words = text.lower().split()
    case ["go", direction]:                    # exact shape; capture a word
        ...
    case "q" | "quit":                         # | = or (on a single value)
        ...
    case g if g >= 1000:                       # guard
        ...
    case []:                                   # empty input
        ...
    case _:                                    # wildcard, LAST
        ...
# no fall-through; a bare name (case quit:) catches EVERYTHING → use literals
```
