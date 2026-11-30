class CoffeeMachine:
    def __init__(self):
        self.water = 400
        self.milk = 540
        self.beans = 120
        self.cups = 9
        self.money = 550
        self.state = "action"
        self.prompt()

    def prompt(self):
        prompts = {
            "action": "\nWrite action (buy, fill, take, remaining, exit):",
            "buy": "\nWhat do you want to buy? 1 - espresso, 2 - latte, 3 - cappuccino, back - to main menu:",
            "fill_water": "\nWrite how many ml of water you want to add:",
            "fill_milk": "Write how many ml of milk you want to add:",
            "fill_beans": "Write how many grams of coffee beans you want to add:",
            "fill_cups": "Write how many disposable cups of coffee you want to add:",
        }
        print(prompts[self.state])

    def print_state(self):
        print("\nThe coffee machine has:")
        print(f"{self.water} of water")
        print(f"{self.milk} of milk")
        print(f"{self.beans} of coffee beans")
        print(f"{self.cups} of disposable cups")
        print(f"{self.money} of money")

    def make_coffee(self, req_w, req_m, req_b, cost):
        if self.water < req_w:
            print("Sorry, not enough water!")
        elif self.milk < req_m:
            print("Sorry, not enough milk!")
        elif self.beans < req_b:
            print("Sorry, not enough coffee beans!")
        elif self.cups < 1:
            print("Sorry, not enough disposable cups!")
        else:
            print("I have enough resources, making you a coffee!")
            self.water -= req_w
            self.milk -= req_m
            self.beans -= req_b
            self.cups -= 1
            self.money += cost

    def handle_input(self, user_input):
        if self.state == "action":
            if user_input == "buy":
                self.state = "buy"
            elif user_input == "fill":
                self.state = "fill_water"
            elif user_input == "take":
                print(f"\nI gave you {self.money}")
                self.money = 0
            elif user_input == "remaining":
                self.print_state()
            elif user_input == "exit":
                return False
        elif self.state == "buy":
            recipes = {
                "1": (250, 0, 16, 4),
                "2": (350, 75, 20, 7),
                "3": (200, 100, 12, 6),
            }
            if user_input in recipes:
                self.make_coffee(*recipes[user_input])
            self.state = "action"
        elif self.state == "fill_water":
            self.water += int(user_input)
            self.state = "fill_milk"
        elif self.state == "fill_milk":
            self.milk += int(user_input)
            self.state = "fill_beans"
        elif self.state == "fill_beans":
            self.beans += int(user_input)
            self.state = "fill_cups"
        elif self.state == "fill_cups":
            self.cups += int(user_input)
            self.state = "action"
        self.prompt()
        return True


machine = CoffeeMachine()
while machine.handle_input(input()):
    pass
