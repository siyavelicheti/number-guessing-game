import random

MAX_GUESSES = 7


def play():
    secret = random.randint(1, 100)
    attempts = 0
    print(f"I'm thinking of a number from 1 to 100. You have {MAX_GUESSES} guesses.")

    while attempts < MAX_GUESSES:
        text = input("Your guess: ").strip()

        if not text.isdecimal():
            print("Please type a whole number.")
            continue

        guess = int(text)
        attempts += 1

        if guess < secret:
            print("Too low!")
        elif guess > secret:
            print("Too high!")
        else:
            print(f"Correct! You got it in {attempts} tries.")
            return

    print(f"Out of guesses! The number was {secret}.")


while True:
    play()
    if input("Play again? (y/n): ").strip().lower() != "y":
        print("Thanks for playing!")
        break
