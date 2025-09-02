import random

while True:
    choice = ["rock","paper","scissor"]

    compChoice = random.choice(choice)

    userChoice = int(input("Select:\n 1. Rock\n 2. Paper\n 3. Scissor\n"))

    if userChoice == 1:
        print("Player: Rock")
        print("Computer: ",compChoice)
        if compChoice == "rock":
            print("It's a tie!")
        elif compChoice == "paper":
            print("You lose! Computer wins.")
        elif compChoice == "scissor":
            print("You win! Good job")
    elif userChoice == 2:
        print("Player: Paper")
        print("Computer: ",compChoice)
        if compChoice == "rock":
            print("You win! Good job")
        elif compChoice == "paper":
            print("It's a tie!")
        elif compChoice == "scissor":
            print("You lose! Computer wins.")
    elif userChoice == 3:
        print("Player: Scissor")
        print("Computer: ",compChoice)
        if compChoice == "rock":
            print("You lose! Computer wins.")
        elif compChoice == "paper":
            print("You win! Good job")
        elif compChoice == "scissor":
            print("It's a tie!")
    else:
        print("Invalid input")
    playAgain = input("Play again (y/n) ").lower()

    if playAgain != "y":
        break
print("Game Ended")
