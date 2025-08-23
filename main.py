import random

desire = True
while desire:
    tries = 0
    attempts = 0
    win = False
    print("\nWelcome to the Number Guessing Game! \nI'm thinking of a number between 1 and 20. \nYou have 5 chances to guess the correct number.")
    print("\nPlease select the difficulty level:\n1. Easy (10 chances)\n2. Medium (5 chances)\n3. Hard (3 chances)")
    user_difficulty = int(input("\nEnter Your Choice: "))
    computer_num = random.randint(1, 100)
    while tries == 0:
        match user_difficulty:
            case 1:
                print("\nGreat! You have selected the Easy difficulty level.")
                tries = 10
            case 2:
                print("\nGreat! You have selected the Medium difficulty level.")
                tries = 5
            case 3:
                print("\nGreat! You have selected the Hard difficulty level.")
                tries = 3
            case _:
                while user_difficulty < 1 or user_difficulty > 3:
                    print("You selected an invalid difficulty. Try again.")
                    user_difficulty = int(input("\nEnter Your Choice: "))

    print("Let's start the game!")

    while tries:
        guess = int(input("Enter your guess: "))
        if guess == computer_num:
            attempts += 1
            win = True
            print(f"Congratulations! You guessed the correct number in {attempts} attempts")
            break
        elif computer_num > guess:
            print(f"Incorrect! The number is greater than {guess}.")
        elif computer_num < guess:
            print(f"Incorrect! The number is less than {guess}.")
        attempts += 1
        tries -= 1

    if win:
        win = True
    else:
        print("You Lost.")

    again = input("\nWould you like to play again? \nReply \"Yes\" or \"No\": ")

    match again:
        case "Yes":
            desire = True
        case "No":
            desire = False
            print("Ok bye.")
        case _:
            print("You typed something wrong so you're gonna play again.")
            desire = True
