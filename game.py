import random

print("===== NUMBER GUESSING GAME =====")

secret_number = random.randint(1, 100)

attempts = 0
max_attempts = 7

print("I have chosen a number between 1 and 100.")
print("You have", max_attempts, "attempts to guess it.")

while attempts < max_attempts:

    guess = int(input("Enter your guess: "))

    attempts += 1

    if guess < secret_number:
        print("Too low!")

    elif guess > secret_number:
        print("Too high!")

    else:
        print("Correct! 🎉")
        print("You guessed the number in", attempts, "attempts.")
        break

else:
    print("Game Over!")
    print("The correct number was:", secret_number)