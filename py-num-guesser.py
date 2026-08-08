import random
target = random.randint(1,100)

while True:
    userChoice = input("Guess the target or Quit(Q): ")
    if(userChoice == "Q"):
        break
    userChoice = int(userChoice)
    if(userChoice == target):
        print("Success : correct guess...")
        break
    elif(userChoice < target):
        print("your number is too small. Take a bigger guess..")
    else:
        print("your number is too big. Take a smaller guess... ")

print("---GAME OVER----")
