import contextlib
import io
import unittest
from unittest.mock import patch

import game


class GameTests(unittest.TestCase):
    def run_game(self, choices, rolls):
        output = io.StringIO()
        with patch("builtins.input", side_effect=choices), patch(
            "game.random.random", side_effect=rolls
        ) as random_roll, contextlib.redirect_stdout(output):
            result = game.play()
        return result, output.getvalue(), random_roll.call_count

    def test_four_survivals_win(self):
        result, output, _ = self.run_game(["1"] * 4, [0.8] * 4)
        self.assertEqual(result, "win")
        self.assertNotIn("ROUND 5", output)

    def test_death_in_last_round_does_not_win(self):
        result, output, _ = self.run_game(["1"] * 4, [0.8, 0.8, 0.8, 0.1])
        self.assertEqual(result, "lose")
        self.assertNotIn("WINNER", output)
        self.assertIn("Rounds survived: 3 / 4", output)

    def test_invalid_input_does_not_consume_round(self):
        result, _, rolls = self.run_game(["wrong", "2", "q"], [0.8])
        self.assertEqual(result, "quit")
        self.assertEqual(rolls, 1)

    def test_quit_never_rolls(self):
        result, _, rolls = self.run_game(["Q"], [])
        self.assertEqual(result, "quit")
        self.assertEqual(rolls, 0)


if __name__ == "__main__":
    unittest.main()
