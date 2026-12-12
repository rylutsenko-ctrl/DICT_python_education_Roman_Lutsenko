import os
import random

name = input("Enter your name: ")
print(f"Hello, {name}")

score = 0
if os.path.exists("rating.txt"):
    with open("rating.txt", "r", encoding="utf-8") as f:
        for line in f:
            parts = line.split()
            if len(parts) == 2 and parts[0] == name:
                score = int(parts[1])
                break

raw_options = input().strip()
options = [opt.strip() for opt in raw_options.split(",")] if raw_options else ["rock", "paper", "scissors"]
print("Okay, let's start")

while True:
    user = input()
    if user == "!exit":
        print("Bye!")
        break
    if user == "!rating":
        print(f"Your rating: {score}")
        continue
    if user not in options:
        print("Invalid input")
        continue
    comp = random.choice(options)
    if user == comp:
        print(f"There is a draw ({comp})")
        score += 50
    else:
        idx = options.index(user)
        others = options[idx + 1:] + options[:idx]
        losers = others[len(others) // 2:]
        if comp in losers:
            print(f"Well done. The computer chose {comp} and failed")
            score += 100
        else:
            print(f"Sorry, but the computer chose {comp}")
