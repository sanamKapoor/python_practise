# 🔁 Module 4: Loops: Study Notes

> 🗺️ Level 1: The Village · 2026-12-15 → 2026-12-18

## 🧭 Contents
| Quest | Topic | Exercise |
|---|---|---|
| 4.1 | `while` loops, counters & `break` | [q4_1_treasure_counter.py](q4_1_treasure_counter.py) |
| 4.2 | `for` loops & `range()` | [q4_2_rune_forge.py](q4_2_rune_forge.py) |
| 4.3 | `break`, `continue`, and the strange `for...else` | [q4_3_gatekeeper.py](q4_3_gatekeeper.py) |
| 4.4 | Nested loops, `enumerate()`, `zip()` | [q4_4_spell_duel.py](q4_4_spell_duel.py) |
| ⚔️ Boss | Guess the Number | [boss_guess_the_number.py](boss_guess_the_number.py) |

---

## 📖 Quest 4.1: `while` loops, counters & `break`

### 1. `while`: repeat as long as a condition is True
```python
countdown = 3
while countdown > 0:
    print(countdown)
    countdown -= 1
print("🚀 Liftoff!")
```
```
3
2
1
🚀 Liftoff!
```
It works like an `if` that **keeps checking**:
1. Check the condition. If it's False, skip the body and move on.
2. If it's True, run the body, then **go back to step 1**. 🔁

Each pass through the body is called an **iteration**.

### 2. The counter pattern 🔢
```python
round_num = 1                  # 1. start
while round_num <= 3:          # 2. condition
    print(f"Round {round_num}! 🥊")
    round_num += 1             # 3. update (don't forget!)
```
🎯 **Off-by-one alert** (an old weak spot): `<= 3` runs **3** times (1, 2, 3), and `< 3` runs only **2**. Always trace the first and last iterations.

### 3. ☠️ The infinite loop
```python
hp = 10
while hp > 0:
    print("Ouch!")
    # forgot: hp -= 1   → hp is ALWAYS 10 → runs forever 😱
```
If your program freezes and floods the screen, press **`Ctrl+C`** in the terminal to stop it. 🛑 Every `while` needs something **inside** it that eventually makes the condition False.

### 4. The accumulator pattern ➕
```python
total = 0
count = 1
while count <= 4:
    total += count           # add each number to a running total
    count += 1
print(total)                 # 10  (1+2+3+4)
```
This is how you sum prices, count wins, or add up a loss over training steps.

### 5. `while True` + `break`: loop until something happens 🚪
```python
while True:                      # "forever"...
    answer = input("Continue? (y/n): ").strip().lower()
    if answer == "n":
        break                    # ...until break jumps OUT of the loop
    print("Let's go again! 🎲")
print("Bye! 👋")
```
`break` exits the loop **immediately** and skips everything left in the body. This is the standard pattern for **menus**, **games** and **"ask until valid"**:
```python
age_text = ""
while not age_text.isdigit():                 # 🌗 keep asking until it's a number
    age_text = input("Your age: ").strip()
age = int(age_text)                          # safe now! no ValueError
```

### 6. 🔁 Goodbye copy-paste!
Remember the Receipt Printer, with `item_1`, `item_2`, `item_3`... 😅 With a loop, one block of code can handle **any** number of items. (You'll see this in the exercise.)

> 💡 **Why this matters later:**
> - **ML:** a training loop is literally `while epoch < MAX_EPOCHS: train(); if loss < target: break`. That `break` is called **early stopping**. 🤖
> - **FastAPI:** a web server is a giant `while True:` that waits for requests and answers them, forever. 🌐

### 💡 Extra: editor tips (loops mean more nesting!)
| Keys | Does |
|---|---|
| `Ctrl+]` | indent the selected lines **+1 level** (4 spaces) |
| `Ctrl+[` | outdent the selected lines **−1 level** |
| `Alt+Click` | add another cursor |
| bottom-right status bar | should say **"Spaces: 4"** |

If a file uses 2 spaces: click **"Spaces: 2"** in the status bar → **"Convert Indentation to Spaces"** → choose **4**. ✨

### 💡 Extra: text vs number (`"00"` vs `0`)
Comparing the **text** of an answer can miss values that mean the same **number**: `"0"`, `"00"` and `"000"` are all different text.
```python
print("00" == "0")        # False  (different text)
print(int("00") == 0)     # True   (same number)
print("10" > "9")         # False  (text is compared character by character, like a dictionary: "1" comes before "9")
```
🧠 Check numbers **after** the text has become a number. And remember `None` means "no value at all": `10 >= None` is a `TypeError`.

---

## 📖 Quest 4.2: `for` loops & `range()`

### 🤔 `while` vs `for`
| | Use it when… | Example |
|---|---|---|
| `while` | you **don't know** how many rounds there will be | "keep asking until they type `done`" |
| `for` | you **do know**, or you're walking through **a collection** | "do this 5 times" / "check every letter" |

With `for`, Python handles the counter for you. There's no `i = 0` and no `i += 1` to forget, so the infinite-loop bug from 4.1 can't happen. 🎉

### 🔤 Looping over a string
```python
for letter in "GOLD":
    print(letter)
```
```
G
O
L
D
```
`letter` is a new variable that takes **each item in turn**. You can name it anything: `ch`, `c`, `x`.

### 🔢 `range()`: a number generator
```python
for i in range(5):          # 0 1 2 3 4        ← stop is EXCLUDED
for i in range(2, 6):       # 2 3 4 5          ← start, stop
for i in range(0, 10, 3):   # 0 3 6 9          ← start, stop, step
for i in range(5, 0, -1):   # 5 4 3 2 1        ← counting DOWN (step is negative)
```
🧠 **Rules:**
- **`stop` is never included.** `range(1, 6)` gives 1 to 5. To include 6, use `range(1, 7)`.
- `range(n)` runs **exactly n times**.
- If the range points the wrong way, it's **empty** and the loop runs **0 times** with no error: `range(5, 1)` gives nothing. Counting down needs a negative step.

### ➕ The accumulator works the same as before
```python
total = 0
for n in range(1, 5):
    total += n
print(total)        # 10  (1+2+3+4)
```
```python
shout = ""
for ch in "hey":
    shout += ch.upper() + "!"
print(shout)        # H!E!Y!
```

### 🎭 When you don't need the variable, use `_`
```python
for _ in range(3):
    print("⚔️ Attack!")
```
`_` tells the reader: "I only want it to repeat, I don't need the number."

### ⚠️ Two traps
```python
for i in range(3):
    print(i)
    i = 100          # 🙈 does NOT skip anything. The next round sets i again from range.
```
→ prints `0 1 2`. Changing the loop variable **doesn't** steer a `for` loop.

```python
for i in range(1, 4):
    pass
print(i)             # 3. The variable keeps its LAST value after the loop.
```

### 🪄 Combining with `if`
```python
word = "Mississippi"
s_count = 0
for ch in word:
    if ch == "s":
        s_count += 1
print(s_count)      # 4
```
> 💡 *Later:* in ML you write `for epoch in range(10):`, which is exactly this. 🤖

---

## 📖 Quest 4.3: `break`, `continue`, and the strange `for...else`

### 🛑 `break`: leave the loop now
You've used it in `while True`. It works in `for` loops too. It's perfect for **searching**: stop as soon as you find the thing.
```python
for ch in "dragon":
    if ch == "g":
        print("Found g! 🎯")
        break
    print("checking", ch)
```
```
checking d
checking r
checking a
Found g! 🎯
```
`o` and `n` are never checked. The loop stopped as soon as it found `g`. ⚡

### ⏭️ `continue`: skip to the next round
`continue` skips **the rest of this round** and jumps back to the top of the loop for the next item. The loop itself keeps going.
```python
for ch in "a b c":
    if ch == " ":
        continue          # skip spaces
    print(ch.upper(), end="")
```
```
ABC
```
| | What happens |
|---|---|
| `break` | 🚪 leaves the loop completely |
| `continue` | ⏭️ skips the rest of **this** round; the loop goes on |

💡 `continue` often **flattens** code. Instead of wrapping everything in a big `if`, rule out the bad cases first:
```python
for ch in word:
    if not ch.isalpha():
        continue          # 🚫 ignore non-letters
    # ...the real work, no extra nesting...
```

#### ⚠️ The `continue` trap in `while`
```python
i = 0
while i < 5:
    if i == 2:
        continue          # 😱 jumps back up BEFORE i += 1 runs
    i += 1
```
In a `for` loop, `range` moves to the next number for you. In a `while` loop **you** move the counter, and `continue` can skip over that line. Then the loop runs forever. 🔁💀

### 🌀 `for...else`: the strange one
A `for` loop can have an `else`. It runs **only if the loop finished without hitting `break`**.
```python
password = "dragon"
for ch in password:
    if ch.isdigit():
        print("✅ Has a digit.")
        break
else:
    print("❌ No digit found!")   # runs because break never happened
```
🧠 It's easiest to read the `else` as **"no break"**:
- ✅ The loop found something and called `break` → `else` is **skipped**.
- ❌ The loop went through everything without a `break` → `else` **runs**.

Without `for...else`, you'd need a "flag" variable:
```python
found = False
for ch in password:
    if ch.isdigit():
        found = True
        break
if not found:
    print("❌ No digit found!")
```
Both work. `for...else` just saves the flag. (`while` loops can have an `else` too, with the same "no break" rule.)

⚠️ Watch the **indentation**: the `else` lines up with the **`for`**, not with an `if` inside the loop. If it's lined up with the `if`, it's an ordinary if/else that runs on every round.

---

## 📖 Quest 4.4: Nested loops, `enumerate()`, `zip()`

### 🪆 Nested loops: a loop inside a loop
For **each** round of the outer loop, the inner loop runs **all the way through**.
```python
for row in range(1, 3):
    for col in range(1, 4):
        print(f"({row},{col})", end=" ")
    print()            # end the row with a line break
```
```
(1,1) (1,2) (1,3)
(2,1) (2,2) (2,3)
```
🧠 Think of a clock: the minute hand goes all the way round for every single step of the hour hand.
**Total runs = outer × inner**, so 2 × 3 = **6** prints.

#### 🔺 The inner loop can depend on the outer one
```python
for row in range(1, 4):
    print("🧱" * row)          # (string * number works too!)
```
```python
for row in range(1, 4):
    for _ in range(row):       # row 1 → 1 brick, row 2 → 2…
        print("🧱", end="")
    print()
```
Both print:
```
🧱
🧱🧱
🧱🧱🧱
```

#### ⚠️ `break` only leaves the **innermost** loop
```python
for a in range(3):
    for b in range(10):
        if b == 1:
            break              # 🚪 leaves the b-loop only
    print("a is", a)           # still runs for a = 0, 1, 2
```

### 🔢 `enumerate()`: the item **and** its number
You've been writing `range(len(word))` and then `word[i]`. `enumerate` gives you **both at once**:
```python
for i, ch in enumerate("orc"):
    print(i, ch)
```
```
0 o
1 r
2 c
```
For human-friendly numbering, starting at 1 instead of 0:
```python
for num, ch in enumerate("orc", start=1):
    print(f"#{num}: {ch}")      # #1: o   #2: r   #3: c
```
💡 Remember `actual_trial = trial + 1` from the Gatekeeper? `start=1` makes that line unnecessary. 😉

### 🤐 `zip()`: walk two things side by side
```python
for a, b in zip("cat", "car"):
    print(a, b, "✅" if a == b else "❌")
```
```
c c ✅
a a ✅
t r ❌
```
⚠️ **zip stops at the SHORTER one:**
```python
for a, b in zip("dragon", "dra"):
    print(a + b, end=" ")       # dd rr aa   ← "gon" is ignored
```

### 🎒 Quick peek: lists
`enumerate` and `zip` shine with **lists**: several items inside `[ ]`. You've already used them in `in [...]`. (Module 5 covers them fully.)
```python
heroes = ["Ayla", "Bron", "Cyr"]
scores = [90, 75, 82]

for rank, (hero, score) in enumerate(zip(heroes, scores), start=1):
    print(f"{rank}. {hero}: {score}")
```
```
1. Ayla: 90
2. Bron: 75
3. Cyr: 82
```
🤯 That combines all three tools in one line, and you'll read code like this all the time in ML (`for epoch, (x, y) in enumerate(zip(...))`).

### 🧭 Which tool when?
| You need… | Use |
|---|---|
| just the items | `for ch in word:` |
| items **+ their position** | `for i, ch in enumerate(word):` |
| two sequences **together** | `for a, b in zip(x, y):` |
| a grid / every combination | nested loops |
| only numbers | `for n in range(...):` |

### 💡 Extra: the "fake guard" 💂 and the two honest loops
```python
attempts = 0
while attempts < 999999:
    spell = input("Spell: ")
    if spell == "cast":
        break
```
1. 🔍 Is there any line inside the loop that **changes** `attempts`? No.
2. 🤔 So `0 < 999999` is True every time it's checked.
3. 🚪 The **only** real way out is the `break`.

The `while` line is a **fake guard**: it looks like it limits the loop ("at most 999999 tries"), but it never does anything. Worse, it **misleads** the reader, who will look for the code that counts the attempts. 🕵️ The same goes for an always-true `if` (like `if streak >= 0:` when the streak can never be negative).

```python
# A: the condition does the work (no break needed)
spell = input("Spell: ")
while spell != "cast":
    spell = input("Spell: ")
```
```python
# B: the break does the work (the condition says so)
while True:
    spell = input("Spell: ")
    if spell == "cast":
        break
```
| | A | B |
|---|---|---|
| How it ends | the condition becomes False | `break` |
| `input()` is written | **twice** (before and inside) | **once** |
| Honest? | ✅ | ✅ |

Both are fine. ❌ The one to avoid is a condition that **pretends** to guard the loop (`attempts < 999999` that never changes) while `break` actually does the job. Also avoid mixing them: adding an `if spell == "cast": break` inside version A checks the same thing twice.

> 🧠 **One rule:** let **either** the condition **or** `break` end the loop, and make the code say which one it is.

---

## ⚔️ Boss: Guess the Number 🎲 → [boss_guess_the_number.py](boss_guess_the_number.py)

### 📖 Boss briefing: your first `import` 🎲
Python ships with a big toolbox of **modules**. You load one with `import`:
```python
import random

roll = random.randint(1, 6)     # a random whole number: 1, 2, 3, 4, 5 or 6
print(f"🎲 You rolled {roll}")
```
- `import random` goes at the **top** of the file, once.
- `random.randint(a, b)` means "from the `random` module, use `randint`".

#### ⚠️ The trap: `randint` includes BOTH ends
| | 1 to 6 means… |
|---|---|
| `range(1, 6)` | 1, 2, 3, 4, 5 ← stop **excluded** |
| `random.randint(1, 6)` | 1, 2, 3, 4, 5, **6** ← both **included** |

Two tools, two different rules. 🙃 Mix them up and your dice can never roll a 6!

#### 🪆 The boss has three loops inside each other
```
🔁 replay loop            "Play again?"         → how does it end?
   🔁 attempts loop       Attempt 1/7, 2/7…     → for...else 🌀
      🔁 input loop       "abc" → ask again     → doesn't use up an attempt!
```
✏️ Before you write any code, decide **which kind of loop** each one is and **how it ends**. That's the boss's real puzzle. 🧠

### 💡 Extra: redundant checks turn into bugs
- 🔗 Python lets you write a range check as **one** chained comparison: `low <= x <= high`. Convert the text to a number **once**, then compare it.
- 💡 A redundant check looks harmless until something changes. A leftover "is it zero?" test next to a "below the minimum?" test does nothing extra while the minimum is 1, but it wrongly **rejects 0** as soon as the minimum becomes 0. 🐛
- In an `if`/`elif` chain, each `elif` already **knows** the earlier conditions were False, so don't repeat them (`elif diff <= WARM_GAP and ...` after `if diff > WARM_GAP`). And an `else` that no value can reach is dead code.

---

## 🧾 Cheat sheet
```python
while cond:            # repeat while cond is True; something inside must make it False
while True:            # loop that ends ONLY through break (menus, games, ask-until-valid)
    if done: break     # break: leave the innermost loop now
    if skip: continue  # continue: skip the rest of THIS round (in while: update the counter first!)
for ch in word:        # each item in turn
for i in range(n):     # 0..n-1 (n times)       range(a, b): a..b-1     range(5, 0, -1): 5 4 3 2 1
for _ in range(3):     # repeat, number not needed
for i, ch in enumerate(word, start=1):   # position + item
for a, b in zip(x, y):                   # side by side, stops at the SHORTER one
for ...:
    ...
else:                  # runs only if the loop ended WITHOUT break ("no break")
import random
random.randint(1, 6)   # 1..6, BOTH ends included (unlike range!)
```
| Rule | Remember |
|---|---|
| `range` stop | never included; a wrong-way range is empty (0 runs, no error) |
| After a `for` loop | the variable keeps its **last** value |
| Changing the loop variable | doesn't steer a `for` loop |
| Nested loops | inner runs fully for each outer round; total = outer × inner |
| Patterns | counter (`n += 1`), accumulator (`total += x`, `text += ch`), "biggest so far" |
| Text vs number | `"00" != "0"` but `int("00") == 0`; check `.isdigit()` before `int()` |
| Honest loops | the condition **or** `break` ends the loop, never a fake guard |
| Range check | `low <= x <= high`, convert once |
| `Ctrl+C` | stops a runaway loop in the terminal |
