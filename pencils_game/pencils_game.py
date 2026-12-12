import random

while True:
    raw = input("How many pencils would you like to use:\n")
    if not raw.isdigit():
        print("The number of pencils should be numeric")
        continue
    pencils = int(raw)
    if pencils == 0:
        print("The number of pencils should be positive")
        continue
    break

while True:
    turn = input("Who will be the first (John, Jack):\n")
    if turn not in ("John", "Jack"):
        print("Choose between 'John' and 'Jack'")
        continue
    break

while pencils > 0:
    print("|" * pencils)
    print(f"{turn}'s turn!")
    if turn == "John":
        while True:
            move = input()
            if move not in ("1", "2", "3"):
                print("Possible values: '1', '2' or '3'")
                continue
            taken = int(move)
            if taken > pencils:
                print("Too many pencils were taken")
                continue
            break
    else:
        if pencils == 1:
            taken = 1
        elif pencils % 4 == 1:
            taken = random.randint(1, 3)
        else:
            taken = (pencils - 1) % 4
        print(taken)
    pencils -= taken
    turn = "Jack" if turn == "John" else "John"

print(f"{turn} won!")
