# NORMAL_TEMPERATURE = 37.5
# temperature = 84.8
# if temperature > NORMAL_TEMPERATURE:
#     print(f"Fever! {temperature - NORMAL_TEMPERATURE:.1f} degrees above normal")

# color = input("Color (red/green/blue): ").strip().lower()
# if not color or color not in ["red", "green", "blue"]: color = ""
# print(color)

# cost = 20
# print(10 >= cost)

# n = 1
# while n < 4:
#     print(n)
#     n += 1
# print("done", n)

# x = 10
# while x > 0:
#     print("Hi")
#     x -= 3
# print(x)

# lives = 3
# while lives > 0:
#     print("You lost a life!")
#     lives -= 1

# total = 0
# while True:
#     total += 5
#     if total >= 20:
#         break
#     print(total)
# print("final", total)

# count = 0
# while count >= 0:
#     word = input("Word (or 'stop'): ")
#     if word == "stop":
#         break
#     count += 1

# print(count)

# print("00" == "0")
# print(int("00") == 0)
# print("10" > "9")

# for i in range(2, 11, 3):
#     print(i, end=" ")

# for i in range(5, 0, -1):
#     print(i, end=" ")

# count = 0
# for ch in "AbrAcadabra":
#     if ch in "aeiou":
#         count += 1
# print(count)

# count = 0
# for i in range(0, 10, 2):
#     count += 1;

# print(count)

# hp = 10
# while hp > 0:
#     hp -= int(input("Damage: "))

# name = input("Name: ")
# while name and not input("Command: "):
#     cmd = input("Command: ")
#     if cmd == "quit":
#         break

# total = 0
# for n in range(3, 8, 2):
#     total += n
# print(n, total) # 7, 15

# RANGE = 3
# for letter in range(0, len(word), RANGE):
#     print(word[letter], end="")

# for n in range(1, 10):
#     if n % 2 == 0:
#         continue
#     if n > 6:
#         break
#     print(n, end=" ")

# for ch in "xenon":
#     if ch == "x":
#         print("found")
#         break
# else:
#     print("no x")
# print("end")

# i = 0
# while i < 5:
#     if i == 2:
#         i += 1
#         continue
#     print(i)
#     i += 1

# for n in range(5, 1):
#     print("inside")
#     break
# else:
#     print("else ran")

spell = input("Spell: ")
while spell != "cast":
    spell = input("Spell: ")
    # if spell == "cast":
    #     break

# FLOORS = 6
# for floor in range(1, FLOORS):
#     print(f"Floor {floor}")

# i = -1
# while i < 4:
#     i += 1
#     if i == 2:
#         continue
#     print(i)

# for row in range(1, 4):
#     for col in range(row):
#         print("*", end="")
#     print()

# for a in range(3):
#     for b in range(4):
#         if b == 2:
#             break
#         print("hi")

# for i, ch in enumerate("orc", start=1):
#     print(i, ch, end=" | ")

# count = 0
# for x, y in zip("dragon", "dRaw"):
#     if x == y:
#         count += 1
# print(count)