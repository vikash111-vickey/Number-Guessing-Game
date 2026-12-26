
import random


class NumberGuessingGame:
    def __init__(self, difficulty="easy"):
        self.difficulty_settings = {
            "easy": {"minimum": 1, "maximum": 50, "attempts": 10},
            "medium": {"minimum": 1, "maximum": 100, "attempts": 7},
            "hard": {"minimum": 1, "maximum": 200, "attempts": 5},
        }

        if difficulty not in self.difficulty_settings:
            raise ValueError("Choose easy, medium, or hard.")

        self.difficulty = difficulty
        settings = self.difficulty_settings[difficulty]

        self.minimum = settings["minimum"]
        self.maximum = settings["maximum"]
        self.max_attempts = settings["attempts"]

        self.secret_number = random.randint(
            self.minimum, self.maximum
        )

        self.attempts_used = 0
        self.won = False

    def make_guess(self, guess):
        if not isinstance(guess, int) or isinstance(guess, bool):
            raise ValueError("Guess must be an integer.")

        if guess < self.minimum or guess > self.maximum:
            raise ValueError(
                f"Enter a number between {self.minimum} and {self.maximum}."
            )

        if self.won or self.attempts_used >= self.max_attempts:
            raise ValueError("The game is already over.")

        self.attempts_used += 1

        if guess == self.secret_number:
            self.won = True
            return "correct"

        if self.attempts_used >= self.max_attempts:
            return "game_over"

        if guess < self.secret_number:
            return "too_low"

        return "too_high"

    def calculate_score(self):
        if not self.won:
            return 0

        return (self.max_attempts - self.attempts_used + 1) * 10

    def is_game_over(self):
        return self.won or self.attempts_used >= self.max_attempts


def play_game():
    print("\n===== NUMBER GUESSING GAME =====")
    print("1. Easy   (1-50, 10 attempts)")
    print("2. Medium (1-100, 7 attempts)")
    print("3. Hard   (1-200, 5 attempts)")

    difficulty_options = {
        "1": "easy",
        "2": "medium",
        "3": "hard"
    }

    choice = input("Choose difficulty (1/2/3): ").strip()

    if choice not in difficulty_options:
        print("Invalid difficulty selection.")
        return

    game = NumberGuessingGame(difficulty_options[choice])

    print(f"\nGuess a number between {game.minimum} and {game.maximum}.")

    while not game.is_game_over():
        try:
            guess = int(input("Enter your guess: "))
            result = game.make_guess(guess)

            if result == "correct":
                print("Congratulations! You guessed correctly!")
                print(f"Your score: {game.calculate_score()}")

            elif result == "too_low":
                print("Too low! Try a higher number.")

            elif result == "too_high":
                print("Too high! Try a lower number.")

            elif result == "game_over":
                print("No attempts left!")

        except ValueError as error:
            print(f"Invalid input: {error}")

    if not game.won:
        print(f"The correct number was {game.secret_number}.")


def main():
    while True:
        play_game()

        replay = input("\nWould you like to play again? (yes/no): ").strip().lower()

        if replay not in ("yes", "y"):
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
