# 🔢 Module 2: Operators & Strings: Study Notes

> 🗺️ Level 1: The Village · 2026-12-05 → 2026-12-08

## 🧭 Contents
| Quest | Topic | Exercise |
|---|---|---|
| 2.1 | Math operators: `// % **`, precedence, `round`, `abs` | [q2_1_loot_splitter.py](q2_1_loot_splitter.py) |
| 2.2 | Comparison & logical operators: `and / or / not` | [q2_2_gate_guard.py](q2_2_gate_guard.py) |
| 2.3 | Strings: indexing, slicing, `len`, immutability | [q2_3_scribes_decoder.py](q2_3_scribes_decoder.py) |
| 2.4 | String methods & f-strings | [q2_4_guild_registrar.py](q2_4_guild_registrar.py) |
| ⚔️ Boss | The Receipt Printer 🧾 | [boss_receipt_printer.py](boss_receipt_printer.py) |

---

## 📖 Quest 2.1: Math Operators ➗

*You leave the Village center and reach the **Market Square**. Merchants are shouting prices, swapping coins and splitting loot. Everyone here does math all day. 🪙*

### 1. The 7 math operators
| Op | Name | Example |
|---|---|---|---|
| `+` | add | `7 + 2` |
| `-` | subtract | `7 - 2` |
| `*` | multiply | `7 * 2` |
| `/` | divide | `7 / 2` |
| `//` | floor division | `7 // 2` |
| `%` | modulo (remainder) | `7 % 2` |
| `**` | power | `7 ** 2` |

### 2. `//` and `%` work as a pair 🤝
Think of sharing **17 cookies among 5 friends** 🍪:
```python
17 // 5    # 3  → each friend gets 3 cookies
17 % 5     # 2  → 2 cookies are left over
```
They're perfect for converting units:
```python
total_minutes = 135
hours = total_minutes // 60     # 2
minutes = total_minutes % 60    # 15   → "2h 15min"
```
⚠️ **Watch out with negative numbers:** `//` rounds **down**, which means toward minus infinity, not toward zero:
```python
-7 // 2    # -4   (not -3!)
```

### 3. `%`: the most useful operator nobody expects 🦸
| Use | Code | Idea |
|---|---|---|
| Even or odd? | `n % 2` | `0` → even, `1` → odd |
| Last digit | `1234 % 10` | `4` |
| Wrapping around, like a clock ⏰ | `(22 + 5) % 24` | `3` → 22:00 + 5 hours = 03:00 |
| Taking turns 🎲 | `turn % 3` | cycles through 0, 1, 2, 0, 1, 2… for 3 players |

### 4. `**`: powers *and* roots
```python
2 ** 10     # 1024
16 ** 0.5   # 4.0   ← raising to 0.5 gives the square root!
```

### 5. Order of operations 📐
Python follows math rules, from highest priority to lowest:
```
1. ( )           parentheses
2. **            power
3. -x            a negative sign in front of a number
4. * / // %      left to right
5. + -           left to right
```
Two traps:
```python
-3 ** 2       # -9    ← ** runs BEFORE the minus sign, so it's -(3**2)
(-3) ** 2     # 9
2 ** 3 ** 2   # 512   ← ** goes RIGHT to left, so it's 2 ** 9
```
💡 **If you're not sure, add parentheses.** Clear code is better than clever code.

### 6. Shortcut operators
Every operator has a shortcut version: `+=  -=  *=  /=  //=  %=  **=`
```python
gold = 100
gold //= 3      # same as gold = gold // 3  → 33
```

### 7. `round()` and `abs()`
```python
abs(-7)            # 7     the distance from zero
round(3.14159, 2)  # 3.14  round to 2 decimal places
round(2.5)         # 2  😲
round(3.5)         # 4  😲
```
**Why?** Python uses **"banker's rounding"**: when a number is exactly halfway between two whole numbers, it rounds to the nearest **even** number. This avoids always rounding up, which would push totals higher over thousands of calculations. Banks and statistics software use this method for that reason.

> 💡 **Why this matters later:**
> - **ML:** `(prediction - actual) ** 2` is the squared error, the heart of how many models learn. `if step % 100 == 0:` is how training code logs progress every 100 steps.
> - **FastAPI:** pagination. Showing results 21–30 is `offset = (page - 1) * page_size`, and working out the number of pages uses `//`.

### 💡 Extra: the off-by-one bug 🐛
When counting starts at **0**, the remainder already *is* the position. Don't subtract 1:
```
day 0 → Monday     (0 % 7 = 0)
day 1 → Tuesday    (1 % 7 = 1)
day 2 → Wednesday  (2 % 7 = 2)
...
day 100 → 100 % 7 = 2 → Wednesday ✅
```
Subtracting 1 would only be needed if Monday were **day 1**. ⚠️ Python lists (Module 5) and string indexes (Quest 2.3) also start counting at **0**, so this exact bug will try to catch you again.

### 💡 Extra: a math puzzle from the check 🧠
`(m % (60 * 24)) % 60` always gives **the same result** as just `m % 60`. Why? Because a whole day (1440 minutes) is an exact multiple of 60, so removing whole days never changes the leftover minutes.

---

## 📖 Quest 2.2: Comparison & Logical Operators 🔀

*Guards stand at the Market Square gate, checking every traveler: "Old enough? Carrying enough gold? Not on the wanted list?" 💂 Every question has a **yes** or **no** answer.*

### 1. Comparison operators always give a `bool`
| Op | Meaning | Example |
|---|---|---|---|
| `==` | equal to | `5 == 5` |
| `!=` | not equal to | `5 != 3` |
| `<` `>` | less / greater than | `3 < 5` |
| `<=` `>=` | less or equal / greater or equal | `5 >= 5` |

⚠️ **`=` vs `==`:** `=` **assigns** a value (moves the name tag). `==` **asks a question** ("are these equal?").
```python
is_adult = age >= 18    # the right side asks a question; the answer (True/False) gets stored
```

### 2. Comparing different types 🧪
```python
5 == 5.0      # True   ← int and float with the same value are equal
"5" == 5      # False  ← text is never equal to a number (no crash, just False)
"5" < 5       # 💥 TypeError: Python won't guess how to order text vs numbers
```

### 3. Comparing strings: alphabetical, with two surprises 🔤
Strings are compared **one character at a time**, from left to right:
```python
"apple" < "banana"   # True   (a comes before b)
"Zebra" < "apple"    # True 😲 every UPPERCASE letter comes before every lowercase letter
"10" < "9"           # True 😱 it compares "1" vs "9" first, and "1" comes before "9"
```
That last one matters a lot. If you forget to convert `input()` with `int()`, your number comparisons will give wrong answers **without any error**.

### 4. Chained comparisons ✨ (a Python specialty)
```python
age = 15
13 <= age < 20       # True. Is age between 13 and 19? Reads just like math!
```

### 5. 🌊 Comparing floats: never use `==`
```python
0.1 + 0.2 == 0.3                   # False 😭 (remember 0.30000000000000004?)
abs((0.1 + 0.2) - 0.3) < 0.000001  # True ✅ "Are they close enough?"
```

### 6. Logical operators: `and`, `or`, `not`
| Expression | It's `True` when… |
|---|---|
| `a and b` | **both** are True |
| `a or b` | **at least one** is True |
| `not a` | it flips: True ↔ False |

```python
has_ticket = True
has_gold = False
has_ticket and has_gold    # False
has_ticket or has_gold     # True
not has_gold               # True
```
**Priority:** `not` → `and` → `or`. Just like with math, use parentheses when it's not obvious:
```python
not (has_ticket and has_gold)    # True
```

### 7. 🎁 Bonus trick: `or` as a fallback value
`or` actually returns **one of its values**, not always `True` / `False`. It returns the first truthy value it finds:
```python
name = input("Name? ") or "Stranger"   # if the user just presses Enter, "" is falsy → name = "Stranger"
```

> 💡 **Why this matters later:**
> - **ML:** filtering data is comparisons, e.g. `df[df["age"] > 30]` keeps rows where age is over 30. ⚠️ In pandas you'll combine conditions with `&` and `|` instead of `and` / `or`. Today's lesson is the foundation for that.
> - **FastAPI:** rules like "quantity must be between 1 and 100" (`1 <= qty <= 100`) are built into the framework, for example `Query(ge=1, le=100)`.

### 💡 Extra: boundaries and duplicated logic
- 🚧 **Boundaries matter.** "16+" means `>= 16`, "10+ gold" means `>= 10`, and "13–19" includes both 13 and 19. Testers always check the exact edge, because that's where bugs hide. A `>` that should be `>=` can block someone who is exactly 18 from signing up. It's the boundary cousin of the off-by-one bug.
- 🔁 **When the same logic is written twice, a fix in one place leaves the other one wrong.** Calculate each check **once**, store it in a well-named variable (like `is_old_enough = ...`), and reuse that variable everywhere. Even better than a constant for the number: store the *decision* itself once:
  ```python
  is_adult = age >= ADULT_AGE
  ```

---

## 📖 Quest 2.3: Strings: Indexing & Slicing ✂️

*You enter the **Scribe's Workshop**, where old scrolls are cut, copied and decoded letter by letter. 📜*

### 1. A string is a sequence of characters
Every character has a **position number**, called an **index**. Counting starts at **0**! ⚠️
```
 word = "PYTHON"

  P   Y   T   H   O   N
  0   1   2   3   4   5     ← positive index (counting from the start)
 -6  -5  -4  -3  -2  -1     ← negative index (counting from the end)
```
```python
word[0]     # "P"   the first character
word[3]     # "H"
word[-1]    # "N"   the last character (the easy way!)
word[-2]    # "O"
len(word)   # 6     how many characters
```
🪤 **The off-by-one trap:** the string has 6 characters, so the last index is **5**, not 6.
```python
word[6]     # 💥 IndexError: string index out of range
```
The off-by-one bug from Quest 2.1's calendar puzzle shows up here too: **the last index is always `len(s) - 1`**. (Or just use `-1`.)

### 2. Slicing: cutting out a piece ✂️
```python
word[start:stop]     # from start UP TO, but NOT including, stop
```
```python
word[0:3]    # "PYT"    positions 0, 1, 2 (stops BEFORE 3)
word[2:5]    # "THO"
word[:3]     # "PYT"    leave out start → begin at the start
word[3:]     # "HON"    leave out stop → go to the end
word[-3:]    # "HON"    the last 3 characters
word[:]      # "PYTHON" a full copy
```
💡 **Why isn't `stop` included?** It means `word[:3] + word[3:]` always gives back the full string, and `stop - start` is exactly the length of the slice (`5 - 2 = 3` characters).

🛡️ **Slices are forgiving:** going past the end doesn't crash.
```python
word[2:100]   # "THON"   just stops at the end
word[10:20]   # ""       an empty string, no error
```

### 3. A step: jump through the string 🦘
```python
word[start:stop:step]
word[::2]     # "PTO"     every 2nd character
word[1::2]    # "YHN"     every 2nd, starting at position 1
word[::-1]    # "NOHTYP"  🔄 a negative step goes BACKWARDS, which reverses the string!
```

### 4. Strings can't be changed 🧊
```python
word[0] = "J"     # 💥 TypeError: 'str' object does not support item assignment
```
You can't edit a string. You can only **build a new one**:
```python
new_word = "J" + word[1:]     # "JYTHON"
```

### 5. `in`: is this inside the string? 🔍
```python
"TH" in "PYTHON"    # True
"th" in "PYTHON"    # False (it's case-sensitive!)
"Z" not in "PYTHON" # True
```

> 💡 **Why this matters later:**
> - **ML:** the **exact same slicing syntax** works on lists and NumPy arrays. `data[:800]` / `data[800:]` is how you split data into training and test sets. 🤖
> - **FastAPI:** hiding secrets, e.g. showing only the last 4 characters of an API key: `"****" + key[-4:]`. 🔐

### 💡 Extra: editor & style tips
- 💾 A **● dot** on the VS Code editor tab means your edits aren't saved yet. Press **Ctrl+S** before running or asking for a check.
- ✨ Slices like `s[0:2]` and `s[mid:len(s)]` are correct, but you can **leave out** a start of 0 or a stop at the end (`s[:2]`, `s[mid:]`). It's shorter, harder to get wrong, and it's the style you'll see in ML code (`data[:800]`).
- `"*" * 0` gives an empty string `""`, so repetition handles the "zero times" case without any special code.

---

## 📖 Quest 2.4: String Methods & f-strings 🧵

*You enter the **Tailor's Shop** 🪡, where messy text gets trimmed, stitched and pressed into a neat shape. Every real program has to clean up messy input. Let's learn the tools.*

### 1. Methods: functions that belong to a value
```python
text = "hello"
text.upper()     # "HELLO"
```
A **method** is called with a dot: `value.method()`. A string brings its own set of tools.

🧊 **Remember immutability from 2.3?** String methods **never change** the original. They **return a new string**:
```python
name = "kai"
name.upper()          # gives back "KAI"... and it's thrown away! 🗑️
print(name)           # kai   (unchanged!)

name = name.upper()   # ✅ save the result
print(name)           # KAI
```
🪤 This is the **#1 beginner bug** with string methods.

### 2. Case changers 🔠
```python
s = "dRaGoN sLaYeR"
s.upper()        # "DRAGON SLAYER"
s.lower()        # "dragon slayer"
s.title()        # "Dragon Slayer"   (first letter of every word)
s.capitalize()   # "Dragon slayer"   (first letter only)
```
💡 Use `.lower()` to compare without caring about case: `answer.lower() == "yes"` accepts "YES", "Yes" and "yEs".

### 3. Cleaning 🧹
```python
messy = "   gold coin   \n"
messy.strip()     # "gold coin"     removes spaces, tabs and newlines from BOTH ends
messy.lstrip()    # only the left end
messy.rstrip()    # only the right end
"--==hi==--".strip("-=")    # "hi"   strip specific characters
```
⚠️ `strip` only touches the **ends**, never the middle: `" a  b ".strip()` → `"a  b"`.

### 4. Find & replace 🔍
```python
s = "goblin, goblin, dragon"
s.replace("goblin", "elf")      # "elf, elf, dragon"     (replaces ALL)
s.replace("goblin", "elf", 1)   # "elf, goblin, dragon"  (only the first 1)
s.count("goblin")               # 2
s.find("dragon")                # 16   (index where it starts; -1 if not found)
s.startswith("gob")             # True
s.endswith("!")                 # False
"2026".isdigit()                # True    useful before int()!
"20x6".isdigit()                # False
```

### 5. Chaining ⛓️
Each method returns a string, so you can call the next method on the result straight away:
```python
"  HeLLo WoRLD  ".strip().lower().replace("world", "python")
# "  HeLLo WoRLD  " → "HeLLo WoRLD" → "hello world" → "hello python"
```
It runs **left to right**, one step at a time.

### 6. `split` and `join` ✂️🧵
`split` cuts a string into a **list** of pieces. (Lists get their own module, Module 5. For now, think of one as "a row of values in square brackets".)
```python
"red,green,blue".split(",")     # ['red', 'green', 'blue']
"one  two   three".split()      # ['one', 'two', 'three']   no argument = split on ANY whitespace
"2026-12-06".split("-")         # ['2026', '12', '06']
```
`join` is the opposite. It **glues a list together**, and the glue goes in front of the dot:
```python
"-".join(["2026", "12", "06"])  # "2026-12-06"
" ".join(["hi", "there"])       # "hi there"
"".join(["a", "b", "c"])        # "abc"
```
🧠 **Trick:** `" ".join(messy.split())` collapses any number of spaces into one.

### 7. f-strings: the formatting superpowers 🎨
You've already used `f"{x}"`. Add a **colon** inside the braces to set the format:
```python
price = 3.14159
f"{price:.2f}"       # "3.14"        2 decimal places (rounds)
f"{1234567:,}"       # "1,234,567"   thousands separator
f"{1234.5:,.2f}"     # "1,234.50"    both
f"{0.256:.1%}"       # "25.6%"       as a percentage
```
**Alignment and width** make columns line up:
```python
f"[{'hi':<6}]"       # "[hi    ]"    left-align in 6 characters
f"[{'hi':>6}]"       # "[    hi]"    right-align
f"[{'hi':^6}]"       # "[  hi  ]"    center
f"[{'hi':*^8}]"      # "[***hi***]"  center, fill with *
f"[{42:>5}]"         # "[   42]"
f"[{9.5:>8.2f}]"     # "[    9.50]"  width 8 AND 2 decimals
```
📐 The pattern is `{value:fill align width .precision type}`. Every part is optional.

🐞 **Debug trick:**
```python
gold = 50
print(f"{gold=}")    # gold=50    shows the name AND the value
```

> 💡 **Why this matters later:**
> - **AI/ML:** cleaning text (`.lower().strip()`, removing junk, splitting into words) is **step 1 of every NLP and LLM project**. 🤖 You'll also print `f"Accuracy: {acc:.2%}"` after every training run.
> - **FastAPI:** cleaning user input such as `email.strip().lower()` before saving it to a database. 📧

### 💡 Extra: width is the TOTAL width 📐
```python
f"[{'hi':>5}]"    # [   hi]     5 characters total: 3 spaces + "hi"
f"[{'ok':-^6}]"   # [--ok--]    6 characters total: 2 + "ok" + 2
```
Think of it as **a box that is 5 wide**. The text goes inside it, and only the leftover space gets filled.

### 💡 Extra: variables inside the format spec
Everything after the `:` is read as **literal format text**. Writing `{x:<WIDTH}` makes Python treat the letters W-I-D-T-H as format codes, which crashes:
```
ValueError: Invalid format specifier '<WIDTH' for object of type 'str'
```
To plug a **variable** into the format spec, wrap it in its **own braces** inside the spec:
```python
size = 8
f"[{'hi':>{size}}]"     # [      hi]    → Python first swaps {size} for 8, then applies >8
f"[{3.14159:.{2}f}]"    # [3.14]        works for precision too
```
🏷️ Once a program has two width constants, give each one a name that says *which* width it is (e.g. `LABEL_WIDTH`), because `WIDTH` alone is ambiguous.

### 💡 Extra: compute once, then reuse 🔁
If the same calculation appears twice (`price * qty * 1.18` for the total *and* for the reward points), changing the tax in only one line makes them disagree. Compute it once into a variable, with the rate as a constant (no magic numbers), and reuse it:
```python
total = price * qty * TAX_RATE      # TAX_RATE = 1.18 as a constant (no magic numbers!)
print("Total:", total)
print("Reward points:", total // 10)
```

---

## ⚔️ Boss: The Receipt Printer 🧾 → [boss_receipt_printer.py](boss_receipt_printer.py)

*The **Golden Goblet** tavern is packed 🍺, and the receipt printer just exploded in a cloud of ink. The barkeep looks at you, desperate: "Adventurer... you know f-strings, right?"*

This fight uses everything from Modules 1 and 2:

| ⚔️ Skill | Where |
|---|---|
| `split`, `strip`, `title`, `join` | pulling apart the messy orders |
| `float()`, `int()` | prices and quantities |
| `*`, `+`, percentages | line totals, tax, tip |
| constants | the tax rate and **every width** |
| f-string width, alignment, `,.2f`, `%` | the perfectly aligned columns |

### 💡 Extra: derive widths from constants 🔁
If a column width is typed in several lines (and the borders depend on it), making one column wider means many edits, and missing one makes the output crooked. Store each width **once** and **derive** the total from the parts:
```python
ITEM_COL = 15
PRICE_COL = 8
RECEIPT_WIDTH = ITEM_COL + PRICE_COL    # updates itself!
```
Now **one** edit changes everything.

### 💡 Extra: `join` glue goes only *between* the pieces
```
a  +" | "+  b  +" | "+  c       →  a | b | c
```
Think of fence posts 🪵|🪵|🪵: 3 posts need only 2 rails. Nothing is added after the last piece.

### 💡 Extra: `int()` vs the `%` format type for percentages (float trap) 🕵️
Floats can't store most decimals exactly (Quest 1.3), and `int()` **cuts off** instead of rounding:
```python
0.29 * 100            # 28.999999999999996
int(0.29 * 100)       # 28   😱 → "Tax (28%)"
f"{0.29:.0%}"         # '29%' ✅ multiplies by 100, rounds, adds the % sign
f"{0.1:.0%}"          # '10%'
```
Many developers ship the `int()` version without noticing.

### 💡 Extra: `round()` vs `:.2f` for money
`round()` changes the **number**; `:.2f` controls the **display**:
```python
round(2.5, 2)     # 2.5    the trailing zero is gone
f"{2.5:.2f}"      # '2.50' ✅
```
For money you show to people, use the format spec.

### 💡 Fun fact
`float(" 4.5 ")` and `int(" 10 ")` already **ignore spaces around the number**. Stripping before converting doesn't hurt, but it *is* needed for text such as item names.

---

## 🧾 Cheat sheet

```python
7 / 2 → 3.5   7 // 2 → 3   7 % 2 → 1   7 ** 2 → 49   -7 // 2 → -4   16 ** 0.5 → 4.0
h, m = mins // 60, mins % 60          # unit conversion pair
(hour + n) % 24                       # clock wrap · n % 2 even/odd · n % 10 last digit
-3 ** 2 → -9   (-3) ** 2 → 9   2 ** 3 ** 2 → 512   # ** first, right to left
round(2.5) → 2  round(3.5) → 4  (banker's) · round(x, 2) · abs(-7) → 7
```
| Comparisons & logic | Rule |
|---|---|
| `5 == 5.0` → True · `"5" == 5` → False · `"5" < 5` → TypeError | convert `input()` with `int()` first |
| `"Zebra" < "apple"` · `"10" < "9"` → True | strings compare char by char, UPPER < lower |
| `13 <= age < 20` | chained comparison; "16+" means `>= 16` |
| `abs(a - b) < 1e-6` | never `==` on floats |
| `not` → `and` → `or` | use parentheses |
| `name = input() or "Stranger"` | `or` returns the first truthy value |

```python
s[0]  s[-1]  len(s)          # last index = len(s) - 1
s[2:5]  s[:3]  s[3:]  s[-3:]  # stop is NOT included; slices never crash
s[::2]  s[::-1]              # step; reverse
"J" + s[1:]                  # strings are immutable: build a new one
"TH" in s                    # case-sensitive
s = s.strip().lower()        # methods RETURN a new string: save it!
.upper() .lower() .title() .capitalize() .strip() .lstrip() .rstrip()
.replace(a, b[, n]) .count() .find() → -1 .startswith() .endswith() .isdigit()
"a,b".split(",")   " ".join(parts)   " ".join(messy.split())  # glue only BETWEEN
f"{x:.2f}"  f"{n:,}"  f"{x:,.2f}"  f"{r:.1%}"  f"{rate:.0%}"  f"{x=}"
f"{t:<10}" f"{t:>10}" f"{t:^10}" f"{t:=^32}"   # width = TOTAL width
f"{t:>{WIDTH}}"  f"{x:.{2}f}"                  # variable inside a spec
```
