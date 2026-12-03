import random

levels = {
    "1": "simple operations with numbers 2-9",
    "2": "integral squares of 11-29",
}

while True:
    print("Which level do you want? Enter a number:")
    print("1 - simple operations with numbers 2-9")
    print("2 - integral squares of 11-29")
    level = input()
    if level in levels:
        break
    print("Incorrect format.")

score = 0
for _ in range(5):
    if level == "1":
        a = random.randint(2, 9)
        b = random.randint(2, 9)
        op = random.choice(["+", "-", "*"])
        print(f"{a} {op} {b}")
        res = a + b if op == "+" else (a - b if op == "-" else a * b)
    else:
        a = random.randint(11, 29)
        print(a)
        res = a ** 2
    while True:
        try:
            ans = int(input())
            break
        except ValueError:
            print("Wrong format! Try again.")
    if ans == res:
        print("Right!")
        score += 1
    else:
        print("Wrong!")

save = input(f"Your mark is {score}/5. Would you like to save the result? Enter yes or no.\n")
if save in ("yes", "YES", "y", "Yes"):
    name = input("What is your name?\n")
    with open("results.txt", "a", encoding="utf-8") as f:
        f.write(f"{name}: {score}/5 in level {level} ({levels[level]}).\n")
    print('The results are saved in "results.txt".')
