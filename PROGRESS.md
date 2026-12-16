# 📈 Progress Tracker

## 🎴 Player Card
| | |
|---|---|
| **Rank** | 🐍 Apprentice |
| **XP** | 1105 / 2500 (next: ⚔️ Code Knight) |
| **Level** | 🏡 Level 1: The Village |
| **Current quest** | 4.2 `for` loops & `range()` |
| **Streak** | 7 days 🔥🔥🔥🔥🔥🔥🔥 (best: 7) |
| **Started** | 2026-12-03 |
| **Last session** | 2026-12-16 |
| **Python** | 3.14 |

## 🗺️ World Map
| Level | Modules | Done | Final Boss |
|---|---|---|---|
| 🏡 Village (Basic) | 1–7 | 3/7 | ⬜ Dungeon Escape |
| 🏙️ City (Intermediate) | 8–15 | 0/8 | ⬜ Expense Tracker |
| 🏰 Citadel (Advanced) | 16–22 | 0/7 | ⬜ Async Data Harvester |

## 📜 Quest Log
| Date | Quest | Quiz | Hints | XP | Notes |
|---|---|---|---|---|---|
| 2026-12-03 | 1.1 Your Python playground | 3/4 | 0 | 65 | Solved the `end`/`sep` date trap; learned that the VS Code Tab key inserts spaces, so `\t` is needed |
| 2026-12-03 | 1.2 Variables & naming | 3/4 | 0 | 65 | Avoided the stale `total` trap; at first added new variables instead of renaming; double space from `print`'s default `sep` |
| 2026-12-03 | 1.3 Data types | 3/4 | 0 | 65 | Used f-strings early; dropped the False bool from the sum at first; copied the wrong error message (`int` vs `float`); took 3 checks to finish |
| 2026-12-04 | 1.4 Talking to users | 2/4 | 0 | 60 | Passed 3 secret customers; got `str()` + `+` gluing right; missing closing border and an `conis` typo at first |
| 2026-12-04 | ⚔️ BOSS: The Fortune Teller | — | 0 | 100 | Passed 4 secret customers. Solved the `'` + `"` puzzle with `\'`. The Energy line took 5 checks: thought spaces in the code caused the output space; fixed it after answering questions about `sep` |
| 2026-12-05 | 2.1 Math operators | 3/4 | 0 | 65 | Passed 4 secret parties, including the clock wrapping around; side quest (days) solved; double space in the title at first (`"🪙 ", "..."`) |
| 2026-12-05 | 2.2 Comparison & logical | 4/4 🎯 | 0 | 70 | Got the `and`/`or` structure right the first time; boundaries `>` vs `>=` wrong at first; fixed one copy of the check but not the duplicate; did NOT refactor the checks into variables |
| 2026-12-06 | 2.3 Indexing & slicing | 4/4 🎯 | 0 | 70 | Passed 4 secret scrolls (palindromes, 2-letter word, year `0999`); `len` stored once and reused; side quest (swapped halves) solved; 2 label typos (`|` missing, "Score" vs "Scroll"); had an unused `.split()` at first |
| 2026-12-07 | 2.4 String methods & f-strings | 3/4 | 0 | 65 | Passed 4 secret adventurers; used split/join and list indexing (`[0][0]`) on their own; missing space before `(`; border 30 vs title 32 (duplicated number!) → fixed with a constant; learned nested `{WIDTH}` inside a format spec (not taught in the lesson; I explained it); side quest skipped; `;` at line ends (JS habit) |
| 2026-12-08 | ⚔️ BOSS: The Receipt Printer | — | 0 | 100 | Passed 4 secret customers + castle probe (25,000 gold). Derived WIDTH and SUMMARY_SPACE from the column constants 🔁. Fixed the `int(0.29*100)` → 28% float bug with `:.0%`. Missed `,` on some money lines at first; added comments on the 3rd check. Side quest: `round()` drops the trailing zero (2.5, not 2.50), not fixed. Took 3 checks |
| 2026-12-10 | 3.1 if / elif / else | 4/4 🎯 | 0 | 70 | Passed 9 secret fighters on the FIRST check, including every exact boundary (2× HP, HP, half HP). Constants for all HP/gold. Side quest: chain in the wrong order at first (GOBLIN checked first caught everything) + DRAGON typo → fixed after tracing 500 damage by hand ⭐ (11/11 fighters). Uses `// 2` for half HP (only safe because HP values are even) |
| 2026-12-11 | 3.2 Truthy/falsy, nested, conditional expr | 4/4 🎯 | 0 | 70 | Passed 12 secret adventurers + side quest (spaces-only name) on the 5th check. Truthiness + `int(x) if x else 0` used well. Struggled with the 3-case coins logic (0 / normal / more than hoard): each patch moved the bug to another case (one conditional expression has only 2 outcomes). Final fix: `coins_left = HOARD - coins`, clamped on display. Indents 5 spaces per level (not 4); one-line `if x: print()` |
| 2026-12-13 | 3.3 match-case | 4/4 🎯 | 0 | 70 | Passed 18 secret apprentices on the 8th check. Shape patterns + captures right from the start; wrote a case table (but rows listed 2–3 outcomes, never fixed). Final-outcome logic took 6 checks: independent ifs, `mana_left` truthiness (0 is falsy), `<` → `<=` symptom patch, `else` catching unknown spells; ended with if/elif. Leftovers: side quest uses an if inside `case _` (not a guard) + magic `100`; `mana_left` computed 3×; unused SPELLS list; `spell = spell` no-ops; 3/5/9-space indents |
| 2026-12-14 | ⚔️ BOSS: The Crossroads | — | 0 | 100 | Passed 12 secret travelers + secret ending ⭐ (incl. `f` alias). Nested match → match → if right from check 1; order comment for the endings ✅. Fixes along the way: trailing spaces, `GOLD >= 150` magic number (so the weak spot did NOT clear on check 1), mutating UPPER_CASE `HP`/`GOLD` → `START_HP` + `hp`, banana item regression. 4-space indentation could not be fixed by hand in the editor (3/15/18/21 spaces); the tutor re-indented the whitespace only, with the user's OK. 6 checks |
| 2026-12-15 | 4.1 `while` loops, counters, `break` | 4/4 🎯 | 0 | 70 | Passed 5 secret bags + side quest (heaviest item) on the 3rd check. Capacity validation loop, Loot #N counter that only goes up on a pack, accumulator, and break on done/full were all right on check 1; only the 2 error messages were wrong (`.` baked into the shared constant). Fixed the `00` bug without a hint: `ZERO_CHECK = '0'` (text comparison) → `not int(x)` after `isdigit()` (short-circuit makes it safe). Leftover: `while total <= capacity` is always true (really a `while True`); `temp_total` used once |

## 🎯 Weak Spots (used for the Recall Rounds)
*Concepts to revisit. Each one is cleared after 2 correct recalls.*
- 🧼 None open right now!
- ✅ Cleared on 2026-12-05: `-` in names, keywords vs built-ins, `str * int` repeats, `int("3.5")` crashes
- ✅ Cleared on 2026-12-05 (2.3 recall): `sep` double space (`print("A:", "B", sep="")` → `A:B`), off-by-one boundaries (`age < 5` for 0–4)
- ✅ Cleared on 2026-12-10 (3.1 recall): duplicated logic (stored `price * 1.18` once and reused it; also used derived width constants in the Receipt boss), f-string width = TOTAL width (`[Mead   ]`, `[   3.50]`)
- ✅ Cleared on 2026-12-11 (3.2 recall): `join` glue only between items (`" + ".join(...)` → `2 + 3 + 5`)
- ✅ Cleared on 2026-12-13 (bonus recall): list the cases first (cinema 5/5/6/3, gym 20/30/25/35 incl. the "more than 20" boundary). Keep watching for symptom-patching in exercises.
- ✅ Cleared on 2026-12-15 (4.1 recall): magic numbers (`NORMAL_TEMPRATURE = 37.5` named AND reused in both places). Took 6 recall rounds; keep an eye on it in exercises.
- 👀 Watch (not a weak spot yet): redundant checks like `not color or color not in [...]` / `item and item in ITEMS`, where the second part already covers the first.

## 🏅 Achievements Unlocked
*In progress: (next) 🎯🎯 Deadeye: 10 perfect quizzes (6/10)*
- 👶 **Hello, World**: 2026-12-03
- 🗡️ **Boss Slayer**: 2026-12-04 (The Fortune Teller)
- 🧠 **No Hints Needed**: 2026-12-04 (5 exercises in a row with no hints)
- 🐣 **Rank up: Snakelet**: 2026-12-04
- 🔥 **On Fire**: 2026-12-05 (3-day streak)
- 🗡️🗡️ **Boss Slayer II**: 2026-12-08 (The Receipt Printer, Module 2 complete)
- 🧠🧠 **Mind of Steel**: 2026-12-08 (10 exercises in a row with no hints)
- 🎯 **Sharpshooter**: 2026-12-13 (5 perfect quizzes)
- 🗡️🗡️🗡️ **Boss Slayer III**: 2026-12-14 (The Crossroads, Module 3 complete)
- 🗺️ **Explorer**: 2026-12-14 (found the secret ending)
- 🐍 **Rank up: Apprentice**: 2026-12-14
- 🧼 **Clean Slate**: 2026-12-15 (every weak spot cleared)
- 🔥 **Week Warrior**: 2026-12-16 (7-day streak)

## 🗒️ Session Notes
- 2026-12-03: Roadmap created. Your earlier practice code is in `../concepts/` (basics, OOP, files, errors). Each module has a `skip test` if it already feels easy.
- 2026-12-03: Session 1 done: quests 1.1–1.3 finished, 195 XP, no hints used. Turned off VS Code autocomplete and AI in `learings/python/.vscode/settings.json`. Next session: start with a Recall Round (priority: keywords vs built-ins, `sep` double space), then Quest 1.4.
- 2026-12-04: Module 1 complete 🎉 (Snakelet, 355 XP). Next: Module 2 (Operators & Strings), starting with a Recall Round.
- 2026-12-05: Disk filled up and emptied ROADMAP.md; restored it from a recovered copy. Ollama removed to free space (~21 GB).
- 2026-12-05: Session 3 done: quests 2.1–2.2 finished, first perfect quiz 🎯, 490 XP, no-hint streak 7. Next: Recall Round (off-by-one, `sep`, duplicated logic), then Quest 2.3 (indexing & slicing, 0-based!).
- 2026-12-06: Quest 2.3 done (560 XP, no-hint streak 8, 2nd perfect quiz). Cleared weak spots: `sep` double space, off-by-one boundaries. Next: Quest 2.4 (string methods & f-strings), then the Receipt Printer boss.
- 2026-12-07: Quest 2.4 done (625 XP, no-hint streak 9). Recall: duplicated logic missed in R1, but fixed the real 30/32 duplication in the exercise with a constant. New weak spot: f-string width = TOTAL width. Next: ⚔️ Receipt Printer boss (Recall: width, duplicated logic).
- 2026-12-08: Module 2 complete 🎉 (Receipt Printer boss, 725 XP, no-hint streak 10). Fun fact for later: `float(" 4.5 ")` already ignores surrounding spaces. Next: Module 3 (Decisions), Quest 3.1 `if/elif/else`. Recall: `join` glue, width = total, duplicated logic, `round()` vs `:.2f` for display.
- 2026-12-10: Streak broken (missed 12-09), restarted at 1. Quest 3.1 done (795 XP, no-hint streak 11, Sharpshooter 3/5). Cleared: duplicated logic, f-string width. New weak spot: magic numbers. Next: Quest 3.2 (truthy/falsy, nested, conditional expression).
- 2026-12-11: Quest 3.2 done (865 XP, no-hint streak 12, Sharpshooter 4/5). Cleared: `join`. Next: Recall (magic numbers, case-table thinking, 4-space indents), then Quest 3.3 `match-case`.
- 2026-12-13: Quest 3.3 done (935 XP, no-hint streak 13, 🎯 Sharpshooter unlocked). 8 checks; main struggle: 3 outcomes need if/elif/else, and truthiness of 0. Next: ⚔️ The Crossroads boss (choose-your-own-adventure, 3 endings). Recall: magic numbers (scan every digit), case table → one outcome per row, 4-space indents.
- 2026-12-14: Module 3 complete 🎉 → 🐍 Apprentice (1035 XP, no-hint streak 14, 5-day streak). TODO next time: show multi-cursor / indent tools in VS Code (Alt+Click, Ctrl+] / Ctrl+[) BEFORE Module 4, since loops add more nesting. Recall: magic numbers (1/2), `item if item and item in ITEMS` redundancy → clean once, then plain truthiness. Next: Module 4 (Loops), Quest 4.1.
- 2026-12-15: Quest 4.1 done (1105 XP, no-hint streak 15, 6th perfect quiz, 🧼 Clean Slate). Showed the VS Code indent tools. The user asked to stop checking indentation, since the editor config handles it, so checks now cover logic only. Next: Quest 4.2 (`for` loops & `range()`). Recall: `while cond` vs `while True` (a condition that is always true), redundant checks (watch item), text vs number comparison (`'00'`).
