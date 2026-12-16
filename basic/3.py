# print("-".join(["2026", "12", "10"])) # 2026-12-10
# print(", ".join(["sword", "bow", "shield"])) # sword, bow, shield

# print("".join(["P", "Y"])) #PY
# print(" + ".join(["2", "3", "5"])) # 2 + 3 + 5

# print(f"[{'Mead':<7}]") # [Mead   ]
# print(f"[{3.5:>7.2f}]") # [   3.50]

# total = price * 1.18
# print(f"Price: {total:.2f}")
# print(f"In cents: {total * 100:.0f}")

# print(round(2.5, 2)) # 2.5
# print(f"{2.5:.2f}") # 2.50

# answer = "no"
# if answer == "yes" or "y":
#     print("Welcome!")
# else:
#     print("Goodbye!")

# BONUS_POINT = 90
# if score >= BONUS_POINT:
#       bonus = round(score * 0.1, 2)


# MAX_CHARGE = 20
# FREE_HOURS = 2
# HOURLY_CHARGE = 3;
# usage_hours = int(input("Enter hours : ").strip())
# parking_charge = usage_hours * HOURLY_CHARGE;
# if usage_hours <= FREE_HOURS:
#      print("Free Parking!")
# else:
#      print(f"Parking Fee : {parking_charge if parking_charge <= MAX_CHARGE else MAX_CHARGE} coins")

# 1 -> Free Parking!
# 2 -> Free Parking!
# 5 -> Parking Fee : 15 coins
# 10 -> Parking Fee : 20 coins

# match 'attack':
#     case "n" | "north":
#         print("You go north")
#     case "w" | "west":
#         print("You go west")
#     case "attack":
#         print("You swing!")
#     case _:
#         print("Unknown command")

# match 2:
#     case 1:
#         print("one")
#     case 2:
#         print("two")
#     case 2:
#         print("two again")
#     case _:
#         print("other")

# match "go".split():
#     case ["look"]:
#         print("You look around")
#     case ["take", item]:
#         print(f"You take the {item}")
#     case ["go", direction]:
#         print(f"You walk {direction}")
#     case _:
#         print("Huh?")

# match 50:
#     case 0:
#         print("Broke")
#     case g if g >= 100:
#         print("Rich")
#     case _:
#         print("Getting by")