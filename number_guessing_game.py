import random  # Used to generate a random number

def num_guess_game():
    while True:
        attempts = 0  # Counts the number of guesses
        secret = random.randint(1, 200)  # Generates a random number between 1 and 200

        while True:
            try:
                # Takes a guess from the user
                guess = int(input("let's start! What's your guess ? (1-200) "))

                # Checks if the guess is within the given range
                if guess < 1 or guess > 200:
                    print("Please stay within 1 to 200!")
                else:
                    attempts += 1  # Increases the attempt count

                    # Checks if the user's guess is correct
                    if guess == secret:
                        print("Yay! You won!")
                        break

                    # Gives a hint if the guess is too low
                    elif guess < secret:
                        print("Too low! Go higher!")

                    # Gives a hint if the guess is too high
                    else:
                        print("Too high! Go lower!")

            # Handles invalid input (letters or symbols)
            except ValueError:
                print("Numbers only, please!")

        # Displays the total number of attempts
        print(f"You guessed it in {attempts} attempts!")

        # Asks the user if they want to play again
        ask = input("Ready for another round? (y/n): ").lower()

        # Ends the game if the user enters n
        if ask == "n":
            print("Okay, bye! See you again!")
            break

        # Checks if the user enters an invalid choice
        elif ask != "y" and ask != "n":
            print("Hey! That's not an option!")

            # Gives the user one more chance to choose
            ask_again = input("One last choice! (y/n): ").lower()

            if ask_again == "y":
                continue  # Starts a new round
            else:
                print("Okay, bye! See you again!")
                break

# Calls the function to start the game
num_guess_game()