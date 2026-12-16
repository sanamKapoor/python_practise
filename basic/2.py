# print(17 // 5)
# print(17 % 5)
# print(17 / 5)
# print(2 ** 5)

# print(2 + 3 *4 ** 2)
# print((2 + 3) * 4)
# print(-3 ** 2)

# print(round(2.5))
# print(round(3.5))
# print(abs(-4.5))

# print("-" * 3 + "3" * 2) # ---33
# print(int(float("3.5"))) #3
# print(10 % 4)
# print("A:", "B", sep="")

# price = 100
# qty = 5
# print("Total:", price * qty * 1.18)
# print("Reward points:", price * qty * 1.18 // 10)

# String Methods
print("hello word".upper())
print("hello word".capitalize())
print("hello word".title())

messy = "    gold coin    "
print(messy.strip())
print(messy.lstrip())
print(messy.rstrip())
print("----+++hello  == word---===".strip("-="))

str = "goblin, goblin, dragon"
print(str.replace("goblin", "woo"))
str = str.replace("goblin", "woo", 1)
print(str)
print(str.count("goblin"))
print(str.find("dragon"))
print(str.startswith("dr"))
print(str.endswith("on"))
print("24.3".isdigit())
print("243".isdigit())
print("2x43".isdigit())

print("2026-12-07".split("-"))
print("hello python".split(" "))
print("a,b,,c".split(","))
print("  many    spaces  ".split())
print("-".join(["2026", "12", "06"]))

print(f"{4.12478:.2f}")
print(f"{1234567:,}")
print(f"{123456.7626:,.2f}")
print(f"{0.256:.2%}")

print(f"[{'hi':<6}]")
print(f"[{'hi':>6}]")
print(f"[{'hi':^6}]")
print(f"[{'hi':*^6}]")
print(f"[{9.567:>8.2f}]")

name = "  kai  "
print(f"Hello, {name}!")
print(f"{2500000:,}")
print(f"{7.5:.2f}")

print("PYTHON"[::2])  #PTO
print("PYTHON"[-2:]) #ON
print(name.strip()[0].upper()+name.strip()[1:])

print(f"[{'cat':>6}]") #[   cat]
print(f"[{'GO':*^8}]") #[***GO***]
print(f"[{7:>4}]") #[   7]

print(f"{'Item':<12}{'Price':>8}") # Item           Price
print("-" * 20) 
print(f"{'Sword':<12}{9.5:>8.2f}") # Sword           9.50
print("=" * 20)

text = "a,b,c"
text.upper()
print(" | ".join(text.split(","))) # a | b | c | 