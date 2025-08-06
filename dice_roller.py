import random
def roll_dice():
    dice=random.randint(1,6)
    print(f"you rolled a {dice}")
while True:
    input("Press enter to roll the dice...")
    roll_dice()
    choice=input("Roll again?(yes/no):").lower()
    if choice!="yes":
        print("Thanks for playing!Goodbye.")
        break