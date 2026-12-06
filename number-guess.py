import random

difficulties = {
    "easy": 10,
    "medium": 5,
    "hard": 3,
}

while True:
    user_choice = input(
        "Enter difficulty (easy = 10 guesses, medium = 5 guesses, hard = 3 guesses): "
    ).strip().lower()

    if user_choice not in difficulties:
        print("You didn't choose a valid difficulty.")
    else:
        secret = random.randint(1, 100)
        guesses_left = difficulties[user_choice]
        attempts = 0
        guessed = False

        while attempts < guesses_left:
            raw_input = input(f"Guess #{attempts + 1} (1-100): ").strip()
            try:
                guess = int(raw_input)
            except ValueError:
                print("Invalid input—please enter a whole number.")
                continue

            attempts += 1

            if guess == secret:
                noun = "guess" if attempts == 1 else "guesses"
                print(f"You guessed the number right in {attempts} {noun}!")
                guessed = True
                break
            elif guess > secret:
                print("Your guess is higher.")
            else:
                print("Your guess is lower.")

        if not guessed:
            print(f"Out of guesses! The correct answer was {secret}.")

    play_again = input("Play again? (y/n): ").strip().lower()
    if play_again not in ("y", "yes"):
        print("Thanks for playing!")
        break