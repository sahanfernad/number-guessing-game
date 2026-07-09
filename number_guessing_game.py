import random

# ---------------------------------------------------------
# Prints the intro message before each game starts.
# Takes max_number and max_attempts so it always matches
# whatever difficulty was chosen — no hardcoded values here.
# ---------------------------------------------------------
def welcome_message(max_number, max_attempts):
    print("\nWelcome to the Number Guessing Game!")
    print(f"I have selected a random number between 1 and {max_number}.")
    print(f"You have {max_attempts} attempts to guess the correct number.")
    print("Let's begin!\n")

# ---------------------------------------------------------
# Handles getting a valid integer from the player.
# Loops forever until the input can be converted to int.
# If the player types something that isn't a number,
# int() raises a ValueError, which we catch and handle
# instead of letting the program crash.
# ---------------------------------------------------------
def get_number():
    while True:
        try:
            return int(input("Enter a number : "))
        except ValueError:
            print("Please enter a valid integer.")
            continue

# ---------------------------------------------------------
# Runs one full round of the game from start to finish.
# All game state (random_number, number, attempts) is
# created INSIDE this function, so every call starts fresh
# — nothing carries over from a previous round.
# ---------------------------------------------------------
def play_game(max_number, max_attempts):
    # Pick the secret number for this round only
    random_number = random.randint(1, max_number)

    # Get the player's first guess before the loop starts
    number = get_number()

    # Track how many guesses have been used so far
    attempts = 0

    # Keep looping until the player guesses correctly (break)
    # or runs out of attempts (also break, further down)
    while True:
        if number < random_number:
            print("Your number is less than the random number.")
        elif number > random_number:
            print("Your number is greater than the random number.")
        else:
            # Correct guess — end the game loop immediately
            print("You guessed the correct number!")
            break

        # Only reached if the guess was wrong (too low/high)
        attempts += 1
        attempts_left = max_attempts - attempts

        # Check if the player has used up all their attempts
        if attempts >= max_attempts:
            print(f"You've reached the maximum number of attempts. Game over! The random number was {random_number}.")
            break  # End the game — out of tries
        else:
            # Still have tries left — let them know how many
            print(f"You have {attempts_left} attempts left.")

        # Ask for the next guess and loop back to check it
        number = get_number()

# ---------------------------------------------------------
# Asks the player if they want another round.
# Keeps looping until they answer yes or no clearly —
# anything else is rejected and asked again.
# ---------------------------------------------------------
def play_again():
    while True:
        choice = input("Do you want to play again? (yes/no) ")
        if choice.lower() == "yes":
            return True
        elif choice.lower() == "no":
            return False
        else:
            print("Please enter 'yes' or 'no'.")
            continue

# ---------------------------------------------------------
# Lets the player pick a difficulty level.
# Returns just the number range (max_number) — the number
# of attempts for each difficulty is decided separately
# in the main loop below.
# ---------------------------------------------------------
def choose_difficulty():
    while True:
        difficulty = input("Choose a difficulty level (easy, medium, hard): ")
        if difficulty.lower() == "easy":
            return 10
        elif difficulty.lower() == "medium":
            return 50
        elif difficulty.lower() == "hard":
            return 100
        else:
            print("Please enter 'easy', 'medium', or 'hard'.")

# ---------------------------------------------------------
# Main program loop.
# Runs one game per iteration, then asks to replay.
# Everything (difficulty, attempts, the game itself) resets
# fresh on every loop, since play_game() creates its own
# state each time it's called.
# ---------------------------------------------------------
while True:
    # Ask the player to pick a difficulty for this round
    difficulty_limit = choose_difficulty()

    # Decide how many attempts to give based on difficulty
    if difficulty_limit == 10:
        max_attempts = 5
    elif difficulty_limit == 50:
        max_attempts = 7
    else:
        max_attempts = 10

    # Show the rules for this round, then play it
    welcome_message(difficulty_limit, max_attempts)
    play_game(difficulty_limit, max_attempts)

    # After the round ends, ask if they want to go again
    if not play_again():
        print("\nThanks for playing!")
        break  # Exit the main loop — program ends