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

count = 0
while count >= 0:
    word = input("Word (or 'stop'): ")
    if word == "stop":
        break
    count += 1

print(count)