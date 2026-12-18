# 🐍 Python Quest: From Zero to Pythonista

> **Goal:** Learn Python properly, then go on to **AI/ML** and **FastAPI**.
> **Route:** 3 worlds, 22 modules, 91 quests, 22 boss fights, 3 final bosses.
> **Started:** 2026-12-03 · Progress is tracked in [`PROGRESS.md`](./PROGRESS.md)

```
 🏡 THE VILLAGE        →     🏙️ THE CITY          →     🏰 THE CITADEL        →   🎓 GRADUATION
 Level 1 · Basic             Level 2 · Intermediate      Level 3 · Advanced          FastAPI / AI-ML
 Modules 1–7                 Modules 8–15                Modules 16–22
 👑 Dungeon Escape           👑 Expense Tracker          👑 Async Data Harvester
```

---

## 🎮 How the game works

### Each quest (about 20–40 minutes)
1. **🔁 Recall Round:** 2 quick questions from earlier topics so you don't forget them (starts from Module 2).
2. **📖 Learn:** the concept, explained with examples and analogies, plus where it shows up in AI/ML or FastAPI.
3. **🧠 Quiz:** 3–5 questions: predict the output, spot the bug, multiple choice.
4. **🛠️ Exercise:** I create a starter file in this folder. You write the code, then say `check` and I run it and review it.
5. **📈 Progress saved:** I update `PROGRESS.md` (XP, scores, weak spots).

### Your commands
| Say this | What happens |
|---|---|
| `next` | Start the next quest |
| `hint` | 🔦 **Nudge:** the smallest possible hint, one sentence or question |
| `hint+` | 🧭 **Direction:** which concept or tool to use (asked after a nudge) |
| `hint++` | 🧩 **Blueprint:** the steps in plain English, with no code |
| `check` | I run and review your solution |
| `simpler` | Explain the concept again a different way |
| `stats` | Show your player card |
| `recall` | A surprise review quiz on past topics |
| `skip test` | Prove you already know a module by beating a challenge, then skip it |

> 🚫 **The golden rule:** I never give you the full solution. Hints go up one step at a time.

### XP & ranks
| Action | XP |
|---|---|
| Finish a lesson | +10 |
| Quiz | +5 per correct answer (max 20) |
| Exercise solved | +30 (**+10 bonus if you used no hints**) |
| Boss fight | +100 |
| Final boss | +300 |

| Rank | XP needed |
|---|---|
| 🥚 Hatchling | 0 |
| 🐣 Snakelet | 300 |
| 🐍 Apprentice | 1,000 |
| ⚔️ Code Knight | 2,500 |
| 🛡️ Paladin | 4,500 |
| 🧙 Pythonista | 6,500 |
| 🐉 Py Dragon | 8,500 |

### 🏅 Achievements to unlock
- 👶 **Hello, World:** run your first program
- 🐛 **Bug Squasher:** fix your first traceback on your own
- 🎯 **Sharpshooter:** get a perfect score on 5 quizzes
- 🧠 **No Hints Needed:** solve 5 exercises in a row without hints
- 🔥 **On Fire:** keep a 3-day streak · 🌋 **Unstoppable:** keep a 7-day streak
- 🗡️ **Boss Slayer:** beat your first boss
- 🧙 **Comprehension Wizard:** solve a Data Detective task in one line
- 🎁 **Decorator Artisan:** write a decorator that takes arguments
- ⚡ **Async Ninja:** make code 5× faster with concurrency
- 🧪 **Test Pilot:** write 20 passing tests
- 👑 **World Conqueror:** beat a level's final boss (×3)

---

## 🏡 LEVEL 1: THE VILLAGE (Basic)
*You arrive with nothing but a keyboard. By the end, you'll build a whole dungeon game.*

### Module 1 🌱 First Steps
- [x] 1.1 Your Python playground: running `.py` files, the REPL, `print()`, comments
- [x] 1.2 Variables & naming: assignment, naming rules, `snake_case`, multiple assignment
- [x] 1.3 Data types: `int`, `float`, `str`, `bool`, `None`, `type()`
- [x] 1.4 Talking to users: `input()`, type conversion
- [x] ⚔️ **Boss: The Fortune Teller:** a personalized (and silly) fortune card
> 💡 *Later:* FastAPI automatically converts request data to the types you declare.

### Module 2 🔢 Operators & Strings
- [x] 2.1 Math operators: `// % **`, precedence, `round`, `abs`
- [x] 2.2 Comparison & logical operators: `and / or / not`
- [x] 2.3 Strings: indexing, slicing, `len`, immutability
- [x] 2.4 String methods & f-strings: `split`, `join`, `strip`, `replace`, `f"{x:.2f}"`
- [x] ⚔️ **Boss: The Receipt Printer:** a neatly aligned receipt with tax and tip
> 💡 *Later:* cleaning text is step 1 of every NLP/LLM project.

### Module 3 🔀 Decisions
- [x] 3.1 `if / elif / else`
- [x] 3.2 Truthy/falsy values, nested conditions, the conditional expression
- [x] 3.3 `match-case` pattern matching
- [x] ⚔️ **Boss: The Crossroads:** a choose-your-own-adventure with 3 endings

### Module 4 🔁 Loops
- [x] 4.1 `while` loops, counters, `break`
- [x] 4.2 `for` loops & `range()`
- [x] 4.3 `break`, `continue`, and the strange `for...else`
- [x] 4.4 Nested loops, `enumerate()`, `zip()`
- [x] ⚔️ **Boss: Guess the Number:** with limited attempts, hot/cold hints, and replay
> 💡 *Later:* training an ML model is literally a loop over epochs.

### Module 5 🎒 Collections
- [ ] 5.1 Lists: creating, reading, updating, and deleting items; methods; slicing; sorting
- [ ] 5.2 Tuples & unpacking
- [ ] 5.3 Sets: uniqueness and set math
- [ ] 5.4 Dictionaries: `keys / values / items`, `.get()`, nesting
- [ ] 5.5 Picking the right collection & mutability traps (aliasing, copying)
- [ ] ⚔️ **Boss: The Adventurer's Inventory:** add, use, and sell items; track gold
> 💡 *Later:* JSON from APIs = dicts and lists, everywhere.

### Module 6 🧩 Functions
- [ ] 6.1 `def`, parameters, `return`
- [ ] 6.2 Default, keyword & positional arguments
- [ ] 6.3 `*args` and `**kwargs`
- [ ] 6.4 Scope (LEGB) and why globals are risky
- [ ] 6.5 Docstrings & a first look at recursion
- [ ] ⚔️ **Boss: The Toolkit:** your own utility module (password checker, unit converter…)
> 💡 *Later:* every FastAPI endpoint is just a function.

### Module 7 🛡️ Errors & Files
- [ ] 7.1 Reading tracebacks like a detective
- [ ] 7.2 `try / except / else / finally`
- [ ] 7.3 `raise` & common built-in exceptions
- [ ] 7.4 Files: read, write, append, `with open(...)`
- [ ] ⚔️ **Boss: The Diary Vault:** a journal app that saves entries and survives bad input

### 👑 LEVEL 1 FINAL BOSS: *Dungeon Escape*
A text dungeon game with rooms (dicts), an inventory (lists), HP and random combat, functions everywhere, error-proof input, and **save/load to a file**.

---

## 🏙️ LEVEL 2: THE CITY (Intermediate)
*The city runs on clean code, objects, and data. Time to write Python like a pro.*

### Module 8 ✨ Pythonic Python
- [ ] 8.1 List comprehensions
- [ ] 8.2 Dict & set comprehensions, conditions inside comprehensions
- [ ] 8.3 `lambda` and `sorted / min / max` with `key=`
- [ ] 8.4 `map`, `filter`, `any`, `all`, `zip` tricks
- [ ] 8.5 Advanced unpacking & the walrus `:=`
- [ ] ⚔️ **Boss: Data Detective:** answer questions about a dataset with one-liners

### Module 9 📦 Modules, Packages & Environments
- [ ] 9.1 Imports, your own modules, `if __name__ == "__main__"`
- [ ] 9.2 Packages & `__init__.py`
- [ ] 9.3 Virtual environments, `pip` / `uv`, dependencies
- [ ] 9.4 A tour of the standard library: `pathlib`, `datetime`, `random`, `math`, `collections`
- [ ] ⚔️ **Boss: Package Your Toolkit:** turn your Module 6 toolkit into a real package

### Module 10 🏗️ OOP I: Classes & Objects
- [ ] 10.1 Classes, objects, `__init__`, `self`
- [ ] 10.2 Instance vs class attributes, methods
- [ ] 10.3 `@property` & encapsulation (`_` and `__`)
- [ ] 10.4 `@classmethod` & `@staticmethod`
- [ ] ⚔️ **Boss: The Bank:** accounts, deposits, withdrawals, transaction history

### Module 11 🧬 OOP II: Inheritance & Magic
- [ ] 11.1 Inheritance & `super()`
- [ ] 11.2 Polymorphism & duck typing
- [ ] 11.3 Composition vs inheritance
- [ ] 11.4 Dunder methods: `__str__`, `__repr__`, `__eq__`, `__len__`, `__add__`, `__lt__`
- [ ] 11.5 Abstract base classes
- [ ] ⚔️ **Boss: Creature Arena:** a class hierarchy of creatures that battle
> 💡 *Later:* every PyTorch model is a class that inherits from `nn.Module`.

### Module 12 🧾 Type Hints & Dataclasses
- [ ] 12.1 Type annotations: `list[int]`, `dict[str, float]`, `X | None`
- [ ] 12.2 Running a type checker (mypy / pyright)
- [ ] 12.3 `@dataclass`: defaults, `field`, `frozen`, ordering
- [ ] 12.4 `Enum`
- [ ] ⚔️ **Boss: The Library System:** fully typed, with dataclasses and enums
> 💡 *Later:* FastAPI is built **entirely** on type hints. This module is your FastAPI foundation.

### Module 13 🌐 Data Formats & the Web
- [ ] 13.1 JSON: loading, dumping, serialization
- [ ] 13.2 CSV files
- [ ] 13.3 How HTTP works: methods, status codes, headers, bodies
- [ ] 13.4 Calling real APIs with `httpx` / `requests`
- [ ] ⚔️ **Boss: Weather Reporter:** fetch live weather (no API key needed) and save the history

### Module 14 🐞 Debugging, Logging & Pro Exceptions
- [ ] 14.1 Custom exceptions, exception hierarchies, chaining
- [ ] 14.2 The `logging` module
- [ ] 14.3 Debugging with `breakpoint()` / pdb and your IDE
- [ ] ⚔️ **Boss: Bug Hunt:** I hide 7 bugs in a program; you find them all

### Module 15 🧪 Testing
- [ ] 15.1 Why test? `assert`
- [ ] 15.2 `pytest` basics
- [ ] 15.3 Fixtures & `parametrize`
- [ ] 15.4 Mocking & test-driven development (TDD)
- [ ] ⚔️ **Boss: Test-Drive It:** write the tests first for a shopping cart, then build it

### 👑 LEVEL 2 FINAL BOSS: *Expense Tracker CLI*
Classes, dataclasses, type hints, JSON storage, monthly reports, live currency conversion from an API, logging, and a full pytest suite.

---

## 🏰 LEVEL 3: THE CITADEL (Advanced)
*How Python really works inside, and the exact tools FastAPI and ML libraries are built on.*

### Module 16 🔄 Iterators & Generators
- [ ] 16.1 The iteration protocol: `__iter__`, `__next__`
- [ ] 16.2 Generators & `yield`
- [ ] 16.3 Generator expressions & lazy evaluation
- [ ] 16.4 `yield from`, pipelines, `itertools`
- [ ] ⚔️ **Boss: Log Stream Analyzer:** process a giant log file without running out of memory
> 💡 *Later:* ML data loaders are iterators that feed batches to your model.

### Module 17 🎁 Closures & Decorators
- [ ] 17.1 First-class functions, closures, `nonlocal`
- [ ] 17.2 Writing decorators & `functools.wraps`
- [ ] 17.3 Decorators with arguments, stacking, class decorators
- [ ] 17.4 `functools`: `lru_cache`, `partial`, `reduce`
- [ ] ⚔️ **Boss: Build a Mini Router:** an `@app.get("/path")` decorator registry
> 💡 *Later:* this is **exactly** how FastAPI's `@app.get()` works under the hood.

### Module 18 🚪 Context Managers & Advanced OOP
- [ ] 18.1 The `with` protocol: `__enter__` / `__exit__`, `contextlib`
- [ ] 18.2 Multiple inheritance, MRO, mixins
- [ ] 18.3 `__slots__`, `__getattr__`, a first look at descriptors
- [ ] 18.4 A peek at metaprogramming: `__init_subclass__`, metaclasses
- [ ] ⚔️ **Boss: Timer & Transaction:** context managers for timing code and rolling back changes

### Module 19 🧷 Advanced Typing & Validation
- [ ] 19.1 Generics: `TypeVar` and the new `def f[T](x: T)` syntax
- [ ] 19.2 `Protocol`, `TypedDict`, `Literal`, `Callable`
- [ ] 19.3 `Annotated`
- [ ] 19.4 **Pydantic** models & validation
- [ ] ⚔️ **Boss: Config Validator:** tame messy JSON with Pydantic and readable error messages
> 💡 *Later:* Pydantic is FastAPI's engine for validating requests and responses.

### Module 20 ⚡ Concurrency & Async
- [ ] 20.1 Concurrency vs parallelism, the GIL, and free-threaded Python
- [ ] 20.2 `threading` & `concurrent.futures`
- [ ] 20.3 `multiprocessing`
- [ ] 20.4 `asyncio`: `async / await`, the event loop, coroutines
- [ ] 20.5 `gather`, tasks, timeouts, async HTTP
- [ ] ⚔️ **Boss: Speed Run:** fetch 50 URLs three ways (one by one, with threads, with async) and time each
> 💡 *Later:* FastAPI endpoints are `async def`.

### Module 21 📊 Python for Data & AI (warm-up)
- [ ] 21.1 Jupyter notebooks
- [ ] 21.2 NumPy: arrays, vectorization, broadcasting
- [ ] 21.3 pandas: DataFrames, filtering, `groupby`
- [ ] 21.4 matplotlib: plots that tell a story
- [ ] ⚔️ **Boss: Dataset Explorer:** analyze a real dataset and chart what you find

### Module 22 🧰 Professional Python
- [ ] 22.1 Project structure, `pyproject.toml`, `uv`
- [ ] 22.2 `ruff` (linting and formatting) & pre-commit
- [ ] 22.3 Environment variables, `.env`, config & secrets
- [ ] 22.4 Performance: `timeit`, `cProfile`, Big-O intuition
- [ ] ⚔️ **Boss: Ship It:** polish and package a project like a professional

### 👑 FINAL BOSS: *The Async Data Harvester*
An async pipeline that fetches from several public APIs at once, validates with Pydantic, processes with generators, retries and times calls with decorators, cleans up with context managers, and prints a pandas summary report. Fully typed, tested, linted, and packaged. It's the core logic of a real service, ready to be wrapped in FastAPI.

---

## 🎓 GRADUATION: Choose your next adventure
- 🚀 **FastAPI track:** routing, Pydantic schemas, dependency injection, databases, auth, deployment
- 🤖 **AI/ML track:** the math you need, scikit-learn, PyTorch, LLM apps

*You'll already know everything those frameworks are built on.*
