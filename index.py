import random
def number_guessing_game():
    player = {"name": input("Enter your name pls: "), "attempts": 0}
    print(f"Hello guys{player['name']}! Welcome to the Guessing Game!")

    numbers = list(range(1, 36))
    secret_number = random.choice(numbers)

    while True:
        guess = int(input("Guess a number between 1 and 35: "))
        player["attempts"] += 1

        if guess < secret_number:
            print("Too low! Try again.")
        elif guess > secret_number:
            print("Too high! Try again.")
        else:
            print(f" Congratulations!!! {player['name']}! You guessed it in {player['attempts']} attempts.")
            break
number_guessing_game()