# Session 4 hands-on 2: number guessing game
# Run with: python number_guessing_game.py
# The secret is fixed at 42 for now. In Session 9 you will use the random module.

secret = 42
max_attempts = 5
attempts = 0
guess = 0
while attempts < max_attempts:
    guess = int(input("Guess the number: "))
    attempts += 1
    if guess == secret:
        print(f"You got it! Attempts used: {attempts}")
        break
    elif guess < secret:
        print("Too low")
    else:
        print("Too high")
if guess != secret:
    print(f"Out of attempts. The number was {secret}.")
