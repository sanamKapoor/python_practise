"""
🛠️ Quest 1.3 Exercise: The Potion Lab 🧪

PART A (Inventory): create these 5 variables with these exact values:
    potion_name  = Dragon Tonic   (text)
    potion_count = 12             (whole number)
    price        = 2.5            (decimal)
    is_magical   = True           (yes/no)
    owner        = nothing yet    (no value!)
  Then print one line per variable showing: its name -> its value -> its type.
  Each line must be ONE print() call, and must use type(). No typing "<class ...>" by hand!

PART B (Crash Lab 💥): below are 4 broken lines. For EACH one:
    1. Uncomment it and run the file. Watch it crash.
    2. Write the error NAME (e.g. SomethingError) in a comment next to it.
    3. Fix the line so it prints the expected output.
  ⛔ You may NOT use str(), int() or float() (that's next quest!),
     and you may NOT change any variable's value or type.

PART C (Bool magic ✨): the hero carries:
    has_sword = True, has_shield = False, has_map = True
  Print how many items they carry by ADDING the bools. Don't type 2!

🎯 Final output must be EXACTLY:

potion_name -> Dragon Tonic -> <class 'str'>
potion_count -> 12 -> <class 'int'>
price -> 2.5 -> <class 'float'>
is_magical -> True -> <class 'bool'>
owner -> None -> <class 'NoneType'>
Potions left: 12
Total price: 30.0
Magical? True
====================
Items carried: 2

Run:  python3 q1_3_potion_lab.py      Then tell your tutor: check
"""

# ===== PART A: Inventory =====
# ✍️ your variables + the 5 report lines here
potion_name = "Dragon Tonic"
potion_count = 12            
price = 2.5            
is_magical = True
owner = None

print(f"potion_name -> {potion_name} -> {type(potion_name)}")
print(f"potion_count -> {potion_count} -> {type(potion_count)}")
print(f"price -> {price} -> {type(price)}")
print(f"is_magical -> {is_magical} -> {type(is_magical)}")
print(f"owner -> {owner} -> {type(owner)}")


# ===== PART B: Crash Lab 💥 (uncomment one at a time) =====
print("Potions left:", potion_count)          # error: TypeError: can only concatenate str (not "int") to str
print("Total price:", potion_count * price)   # error: TypeError: can only concatenate str (not "int") to str
print("Magical?", is_magical)                   # error: NameError: name 'Is_Magical' is not defined. Did you mean: 'is_magical'?
print("=" * 20)                                 # error: TypeError: can only concatenate str (not "int") to str


# ===== PART C: Bool magic ✨ =====
# ✍️ your code here
has_sword = has_map = True
has_shield = False
print("Items carried:", has_sword + has_map + has_shield)
