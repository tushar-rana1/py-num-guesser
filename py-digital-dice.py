import random

while True:
    input("Press Enter to roll...")
    print("You rolled:", random.randint(1, 6))

    choice = input("Roll again? (y/n): ").lower()

    if choice != "y":
        break