import random

number = random.randint(1, 10)

attempts = 3

print("===== Number Guessing Game =====")

while attempts > 0:

    guess = int(input("Enter a number (1-10): "))

    if guess == number:
        print("Congratulations! You guessed correctly.")
        break

    elif guess < number:
        print("Too Low!")

    else:
        print("Too High!")

    attempts -= 1

    print(f"Attempts Left: {attempts}")

if attempts == 0:
    print(f"Game Over! Correct Number was {number}")