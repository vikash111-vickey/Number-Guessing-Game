
import unittest
from unittest.mock import patch

from src.number_guessing_game import NumberGuessingGame


class TestNumberGuessingGame(unittest.TestCase):

    def setUp(self):
        self.game = NumberGuessingGame("easy")
        self.game.secret_number = 25

    def test_easy_difficulty_settings(self):
        self.assertEqual(self.game.minimum, 1)
        self.assertEqual(self.game.maximum, 50)
        self.assertEqual(self.game.max_attempts, 10)

    def test_medium_difficulty_settings(self):
        game = NumberGuessingGame("medium")
        self.assertEqual(game.maximum, 100)
        self.assertEqual(game.max_attempts, 7)

    def test_hard_difficulty_settings(self):
        game = NumberGuessingGame("hard")
        self.assertEqual(game.maximum, 200)
        self.assertEqual(game.max_attempts, 5)

    def test_invalid_difficulty(self):
        with self.assertRaises(ValueError):
            NumberGuessingGame("extreme")

    def test_correct_guess(self):
        result = self.game.make_guess(25)
        self.assertEqual(result, "correct")
        self.assertTrue(self.game.won)

    def test_guess_too_low(self):
        result = self.game.make_guess(10)
        self.assertEqual(result, "too_low")

    def test_guess_too_high(self):
        result = self.game.make_guess(40)
        self.assertEqual(result, "too_high")

    def test_attempt_count(self):
        self.game.make_guess(10)
        self.assertEqual(self.game.attempts_used, 1)

    def test_invalid_guess_below_range(self):
        with self.assertRaises(ValueError):
            self.game.make_guess(0)

    def test_invalid_guess_above_range(self):
        with self.assertRaises(ValueError):
            self.game.make_guess(51)

    def test_non_integer_guess(self):
        with self.assertRaises(ValueError):
            self.game.make_guess("twenty")

    def test_boolean_guess(self):
        with self.assertRaises(ValueError):
            self.game.make_guess(True)

    def test_score_after_winning(self):
        self.game.make_guess(25)
        self.assertEqual(self.game.calculate_score(), 100)

    def test_score_after_losing(self):
        for _ in range(10):
            result = self.game.make_guess(10)

        self.assertEqual(result, "game_over")
        self.assertEqual(self.game.calculate_score(), 0)

    def test_game_over_after_winning(self):
        self.game.make_guess(25)
        self.assertTrue(self.game.is_game_over())

    def test_game_over_after_max_attempts(self):
        for _ in range(10):
            self.game.make_guess(10)

        self.assertTrue(self.game.is_game_over())

    def test_no_guess_after_game_over(self):
        for _ in range(10):
            self.game.make_guess(10)

        with self.assertRaises(ValueError):
            self.game.make_guess(25)

    def test_no_guess_after_winning(self):
        self.game.make_guess(25)

        with self.assertRaises(ValueError):
            self.game.make_guess(25)


if __name__ == "__main__":
    unittest.main()
