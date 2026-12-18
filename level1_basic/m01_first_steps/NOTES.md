# 🌱 Module 1: First Steps: Study Notes

> 🗺️ Level 1: The Village · 2026-12-03 → 2026-12-04

## 🧭 Contents
| Quest | Topic | Exercise |
|---|---|---|
| 1.1 | Your Python Playground | [q1_1_notice_board.py](q1_1_notice_board.py) |
| 1.2 | Variables & Naming | [q1_2_rename_the_mess.py](q1_2_rename_the_mess.py) |
| 1.3 | Data Types | [q1_3_potion_lab.py](q1_3_potion_lab.py) |
| 1.4 | Talking to Users | [q1_4_potion_shop.py](q1_4_potion_shop.py) |
| ⚔️ Boss | The Fortune Teller | [boss_fortune_teller.py](boss_fortune_teller.py) |

---

## 📖 Quest 1.1: Your Python Playground

*You step into the Village. An old snake hands you a keyboard: "Make the machine speak, and you can start."* 🐍

### 1. Two ways to talk to Python

**🅰️ The REPL (an interactive chat with Python).** Type `python3` in your terminal:
```
$ python3
>>> 2 + 3
5
>>> "ha" * 3
'hahaha'
>>> exit
```
REPL stands for **R**ead → **E**valuate → **P**rint → **L**oop. Python **automatically shows the result** of every line you type. Use it to test ideas quickly.
> 🎁 Python 3.14 has a nicer REPL than older versions. It has colors, lets you edit multi-line code, and lets you type `exit` without `()`.

**🅱️ Script files (`.py`).** Save code in a file and run all of it at once:
```
$ python3 hello.py
```
⚠️ **The big difference:** a script does **not** show results automatically. If you want to see something, you have to `print()` it.

### 2. `print()`: Python's megaphone 📢
```python
print("Hello, Village!")          # Hello, Village!
print("I am", 25, "years old")   # I am 25 years old   ← commas add spaces
print()                          # prints an empty line
```

`print()` has two hidden settings:

| Setting | Default | What it controls |
|---|---|---|
| `sep` | `" "` (a space) | what goes **between** the items |
| `end` | `"\n"` (a new line) | what goes **after** everything |

```python
print("2026", "12", "03", sep="-")   # 2026-12-03
print("Loading", end="...")
print("done!")                       # Loading...done!   ← same line!
```

Two special characters are useful inside text: `\n` starts a new line and `\t` adds a tab.
```python
print("Line 1\nLine 2")
```

### 3. Comments: notes Python ignores 📝
```python
# This whole line is a comment
print("Hi")  # a comment can also come after code

# Python has no special multi-line comment,
# so just start each line with #
```
Use comments to explain **why** you did something. The code already shows **what** it does.

> 💡 **Why this matters later:** in AI/ML you'll test ideas in Jupyter notebooks, which work like a REPL with superpowers. FastAPI apps are `.py` scripts you run from the terminal.

### 💡 Extra: editor lessons from the exercise
- **The Tab key ≠ a tab character.** VS Code is set by default to replace the Tab key with spaces, so a tab you "press" never makes it into your text. When you need a real tab inside a string, write it as `\t`. You'll run into this again with TSV data files.
- **Check the actual output, not just how it looks.** Spaces can *look* exactly like a tab on screen but are different characters.
- **Save before you run.** A **●** dot on a VS Code tab means unsaved changes. Press **Ctrl+S**, or turn on **File → Auto Save**.
- **Comments: why, not what.** `# print = 30 times` repeats what the code says. `# top border of the notice board` explains why the line is there.

---

## 📖 Quest 1.2: Variables & Naming

*The village storekeeper is overwhelmed. Things are piling up everywhere and nobody knows what anything is. "You," she says, "can you **label** these?"* 🏷️

### 1. A variable is a name tag, not a box 🏷️
```python
gold = 50
```
Read this as **"the name `gold` now points to the value `50`."** The arrow goes from the name to the value:
```
gold ──► 50
```
This mental picture matters more than it looks. Two names can point to the **same** value:
```python
gold = 50
savings = gold      # savings ──► 50 ◄── gold
gold = 80           # gold moves to 80; savings STILL points to 50
print(savings)      # 50
```
Assigning a new value moves the tag. It does **not** change anything else that pointed to the old value.

### 2. `=` means "assign", not "equals" ⚠️
In math, `x = x + 1` makes no sense. In Python it's perfectly normal:
```python
score = 10
score = score + 5   # 1) work out the RIGHT side (10 + 5 = 15)
                    # 2) THEN move the tag `score` to 15
```
**The right side is always worked out first.** (Checking whether two things are equal uses `==`. That's coming in Module 2.)

There's also a shortcut: `score += 5` means the same as `score = score + 5`.

### 3. Tags can switch types 🔄
```python
thing = 42          # an int
thing = "forty-two" # now a str. Python is fine with that
```
Python is **dynamically typed**, which means names don't have fixed types. This gives you freedom, but it can also cause bugs, which is why **type hints** (Module 12) exist. FastAPI depends heavily on those.

### 4. Naming rules 📜

**Must** (otherwise you get a `SyntaxError`):
- Use only letters, digits and `_`
- **Don't** start with a digit
- **Don't** use spaces or `-`
- **Don't** use reserved keywords such as `if`, `for`, `class`, `True`, `import`…
- Names are case-sensitive: `score`, `Score` and `SCORE` are **three different names**

**Should** (Python conventions, the way professionals write it):
| Style | Used for | Example |
|---|---|---|
| `snake_case` | variables, functions | `player_name`, `max_hp` |
| `UPPER_CASE` | constants (values that never change) | `MAX_LEVEL = 99` |
| `PascalCase` | classes (Module 10) | `DragonBoss` |
| `_` | a value you don't care about | `_ = ignore_me` |

🚨 **Don't reuse built-in names** like `print`, `list`, `str`, `sum`, `input` or `type`. Python allows it, but then the built-in stops working:
```python
sum = 10        # 😱 you just replaced the built-in sum() function
```

✅ Good names explain what they hold: `days_until_exam` beats `d`, `x1` or `thing`.

### 5. Multiple assignment ✨
```python
x, y, z = 1, 2, 3        # three at once
a = b = 0                # both point to 0
a, b = b, a              # SWAP them in one line (other languages need a temp variable!)
```

> 💡 **Why this matters later:** ML code has a famous exception to snake_case: `X_train, y_train`. A capital `X` means a 2-D table of data (a matrix), and a lowercase `y` means a single column of answers. Now you'll know why when you see it. 😎

---

## 📖 Quest 1.3: Data Types

*The village alchemist hands you some bottles. "Every value in Python is a different kind of potion. Mix the wrong two and… 💥."*

### The five basic types
| Type | What it holds | Examples |
|---|---|---|
| `int` | whole numbers | `42`, `-7`, `1_000_000` |
| `float` | numbers with a decimal point | `3.14`, `-0.5`, `2.0`, `1e6` |
| `str` | text | `"hello"`, `'Mira'`, `"42"` |
| `bool` | true or false | `True`, `False` (capital first letter!) |
| `NoneType` | "nothing" / no value yet | `None` |

Use `type()` to check what something is:
```python
type(42)       # <class 'int'>
type("42")     # <class 'str'>   ← quotes make it TEXT, even if it looks like a number
type(None)     # <class 'NoneType'>
```

### 🔢 `int`: whole numbers, no size limit
```python
big = 2 ** 100                # 1267650600228229401496703205376. Python handles it easily
population = 8_000_000_000    # underscores just make it easier to read; Python ignores them
```

### 🌊 `float`: decimals, with a strange catch
```python
10 / 2         # 5.0   ← dividing with / ALWAYS gives a float, even if it divides evenly
5 + 2.0        # 7.0   ← int + float → float
0.1 + 0.2      # 0.30000000000000004  🤯
```
**Why `0.1 + 0.2` isn't exactly `0.3`:** computers store decimals in binary, and `0.1` can't be stored exactly in binary. It's like how `1/3` can't be written exactly in decimal (`0.3333…`). Every programming language has this. It's not a Python bug. This means you should **never check if two floats are exactly equal**. You'll learn the right way to compare them later.

### 📝 `str`: text in quotes
```python
'single' == "double"          # same thing
story = """Triple quotes
can span many lines"""
```
Strings support two kinds of "math":
```python
"Py" + "thon"     # "Python"   ← + glues strings together (concatenation)
"ha" * 3          # "hahaha"   ← * repeats (you used this for the "=" * 30 border!)
```

### ✅ `bool`: `True` / `False`
These are used for yes/no decisions (Module 3). Fun fact: a bool is secretly a number. `True` acts like `1` and `False` acts like `0`:
```python
True + True    # 2   (weird, but handy for counting things later!)
```

### 🕳️ `None`: "nothing here (yet)"
```python
winner = None   # no winner yet. This is NOT 0, NOT "", NOT False. It's the absence of a value
```

### 💥 Mixing types: what works and what crashes
```python
5 + 2.5        # ✅ 7.5    (Python safely converts int → float for you)
"ha" * 3       # ✅ "hahaha"
"Age: " + 25   # 💥 TypeError: can only concatenate str (not "int") to str
```
Python **refuses to guess** when it's unclear what you mean. Should `"5" + 5` be `10` or `"55"`? It has no way to know, so it raises an error instead. This strictness is a good thing: it catches bugs early.

> 💡 **Why this matters later:**
> - **ML:** data is made of floats, and that `0.1 + 0.2` problem shows up in model math. Missing values in datasets appear as `None` (or `NaN`, a close cousin).
> - **FastAPI:** if a client sends `"age": "twenty"` where you expect an `int`, FastAPI rejects it automatically, based on types like these.

### 💡 Extra: keyword or built-in? Ask Python
Not sure whether a name is a keyword (can't be used as a name at all) or a built-in (can be overwritten, but then breaks)? Open the REPL (`python3`) and try:
```python
>>> import keyword
>>> keyword.iskeyword("for")
>>> keyword.iskeyword("str")
```
`for` is a keyword; `str` is a built-in function, just like `print`. So `str = "hello"` runs fine, and a later `str(42)` crashes with `TypeError: 'str' object is not callable`.

### 💡 Extra: error messages contain clues 🔍
Two `TypeError`s can say different things. Gluing `"Total price: "` to `potion_count * price` (`12 * 2.5`) gives:
```
TypeError: can only concatenate str (not "float") to str
```
`(not "float")`, not `(not "int")`: an int times a float is a **float** (`30.0`), and the error message tells you the result's type. Read the **last line** of every crash carefully.

---

## 📖 Quest 1.4: Talking to Users

*So far your programs only talk. Now they learn to **listen**.* 👂

### 1. `input()`: ask the user a question
```python
name = input("What's your name? ")   # the program STOPS here and waits for the user to type and press Enter
print("Welcome,", name)
```
```
What's your name? Mira
Welcome, Mira
```
💡 Add a space at the end of the prompt (`"name? "`). Otherwise whatever the user types runs right into the question mark.

### 2. ⚠️ The big rule: `input()` **always** gives you a `str`
Even if the user types a number, you get text:
```python
age = input("Age? ")     # user types 20
print(type(age))         # <class 'str'>   ← "20", not 20
print(age + 1)           # 💥 TypeError
```

### 3. Converting between types 🔄
| Function | Converts to | Examples |
|---|---|---|
| `int()` | whole number | `int("42")` → `42` · `int(7.9)` → `7` (it **cuts off** the decimal, it doesn't round!) |
| `float()` | decimal | `float("3.5")` → `3.5` · `float(3)` → `3.0` |
| `str()` | text | `str(42)` → `"42"` |
| `bool()` | True/False | covered below ⬇️ |

The usual pattern converts the input right away:
```python
age = int(input("Age? "))     # input() runs first, then int() converts what it returns
print("Next year you'll be", age + 1)
```

### 4. 💥 When a conversion fails
```python
int("hello")    # ValueError: invalid literal for int() with base 10: 'hello'
int("3.5")      # ValueError. int() won't accept text that has a decimal point!
```
A **`ValueError`** means "this is the right *type*, but the *value* doesn't make sense." (Compare that with a `TypeError`, which means the type itself is wrong.) In Module 7 you'll learn to catch these errors so your program doesn't crash when a user types something unexpected.

### 5. 🪤 The `bool()` trap
`bool()` doesn't read the *meaning* of the text. It only checks whether something is **empty** or **zero**:
- **Falsy** (counts as False): `0`, `0.0`, `""` (empty string), `None`
- **Truthy** (counts as True): **everything else**

So what does `bool("False")` give? Think about it. 😏 You'll find out in the self-test.

> 💡 **Why this matters later:**
> - **FastAPI:** everything in a URL arrives as **text**. In `/items/42`, the `42` is the string `"42"`. FastAPI converts it to `int` for you, using the same idea as `int()`. If someone visits `/items/abc`, it automatically responds with a clear error.
> - **ML:** when you load a CSV file, numbers often arrive as strings. Converting them is one of the first steps of cleaning data.

### 💡 Extra: commas in `print()` vs gluing with `+`
There are two ways to combine pieces in Python.

**❌ Way 1: commas inside `print()`**
```python
print("Code:", first, second)
```
Here `print()` receives **separate items** and puts them together itself, adding a space between each one (that's `sep` again 👋). The pieces never become a single piece of text. They only end up next to each other on the screen.

**✅ Way 2: gluing with `+`**
```python
first = "Dragon"
second = "Tonic"
potion = first + " " + second    # one new string: "Dragon Tonic"
print(potion)
```
Here **you** combine the pieces into **one new string** before printing. You choose exactly what goes between them (a space, a dash, nothing at all), and you can store the result in a variable and reuse it later.

**🤔 Why it matters:** in real code you often need the combined text as a **value**, for example to save it to a file, send it in an API response, or use it as an ID. `print()` with commas doesn't help there, because it only displays the pieces and doesn't give you back a combined string.

**⚠️ What makes it tricky:** when you mix **text** with **numbers**, `+` crashes (`TypeError`) unless you convert the numbers to text first with `str()`.

### 💡 Extra: shadowing in your own experiments
A scratch file that contains `input = "h1"` will crash on any later `input("...")` call in that file: `input` now points to a string, not the built-in function.

---

## ⚔️ Boss: The Fortune Teller 🔮 → [boss_fortune_teller.py](boss_fortune_teller.py)

*You step into the tent. Incense smoke swirls. A crystal ball floats above a velvet table… "Build me," it whispers, "and I will tell the fortune of everyone who visits."*

### 💡 New puzzle: one line with both `'` and `"`
The card has a line that contains an apostrophe **and** double quotes. Inside a string, a backslash **escapes** a quote so it doesn't end the string:
```python
print('It\'s "magic"')     # It's "magic"
print("It's \"magic\"")    # It's "magic"
```

### 💡 Extra: spaces in your code ≠ spaces in the output
> **Spaces in your *code* between arguments don't affect the output at all.** Python ignores them.
> The space in the output comes from **`print()` itself**. Every time it sees a **comma** between two items, it inserts `sep`, which is a space by default.

So `"a","b"` and `"a", "b"` and `"a" ,   "b"` all print exactly the same thing: `a b`.

> 🚩 **Rule of thumb:** if you see a **comma inside `print()`**, ask yourself: *"Python is going to add a space here. Do I already have one, or is there a tab there?"*

To remove that space, either change how `print()` joins the items (`sep=""`), or stop giving it separate items: put the **whole line in one f-string**, with any calculation inside `{}`.

### 💡 Extra: quotes inside f-strings (Python version note)
```python
print(f"{"⭐" * 3}")   # works on Python 3.12+ only
print(f"{'⭐' * 3}")   # works on every version
```
Reusing the same quote type inside an f-string's `{}` is a `SyntaxError` before Python 3.12. You're on 3.14, but servers you deploy FastAPI apps on later may run older versions.

### 💡 Extra: Ctrl+/ toggles comments
In VS Code, **Ctrl+/** comments or uncomments every selected line. It's easy to comment out a whole block by accident; select the lines and press it again to undo.

---

## 🧾 Cheat sheet

```python
print("a", "b")              # a b      ← comma = sep (a space)
print("a", "b", sep="")      # ab
print("Wait", end="...")     # no newline; next print continues the line
print("x\ty\nz")             # \t = tab, \n = new line (Tab KEY may insert spaces!)
print("=" * 30)              # repeat a string
print('It\'s "ok"')          # escape a quote with \

gold += 5                    # same as gold = gold + 5 (right side first)
a, b = b, a                  # swap, no temp variable
MAX_LEVEL = 99               # UPPER_CASE = constant; snake_case = variables

type(7 / 7)                  # <class 'float'>  (/ always gives a float)
True + True                  # 2
"5" * 5                      # '55555'   "5" + 5 → TypeError

name = input("Name? ")       # input() ALWAYS returns a str
age = int(input("Age? "))    # convert right away
int(7.9)                     # 7 (cuts off, doesn't round)
int("3.5")                   # ValueError (use float() for decimal text)
int(" 12 ")                  # 12 (surrounding spaces ignored)
code = name + "-" + str(age) # glue with +, convert numbers with str()
```

| Rule | Remember |
|---|---|
| Script vs REPL | scripts show nothing unless you `print()` |
| Keyword vs built-in | `for = 5` → `SyntaxError`; `str = "hi"` runs, then `str(42)` → `TypeError` |
| Names | letters, digits, `_`; no leading digit, no `-`, no spaces |
| Falsy values | `0`, `0.0`, `""`, `None` (so `bool("False")` is `True`) |
| `TypeError` vs `ValueError` | wrong type vs right type with a nonsense value |
| Name tags | `b = a; a = 100` doesn't change `b`; recompute derived values yourself |
