import contextlib
import io
from pathlib import Path
import runpy
import unittest
from unittest.mock import patch

GAME = Path(__file__).resolve().parents[1] / "game.py"


class GameTests(unittest.TestCase):
    def run_game(self, choices, rolls):
        output = io.StringIO()
        with patch("builtins.input", side_effect=choices), patch(
            "random.random", side_effect=rolls
        ), patch("time.sleep"), patch("webbrowser.open") as video, contextlib.redirect_stdout(output):
            state = runpy.run_path(str(GAME))
        return state, output.getvalue(), video.call_args.args[0]

    def test_win_after_one_hundred_rounds(self):
        state, output, video = self.run_game(["1"] * 100, [0.8] * 100)
        self.assertEqual(state["overleefde_rondes"], 100)
        self.assertEqual(state["leven"], 10)
        self.assertIn("WINNER", output)
        self.assertIn("Aq5WXmQQooo", video)

    def test_earned_life_is_consumed_and_next_death_ends_game(self):
        state, output, video = self.run_game(["1"] * 12, [0.8] * 10 + [0.1, 0.1])
        self.assertEqual(state["overleefde_rondes"], 10)
        self.assertEqual(state["leven"], 0)
        self.assertIn("you used a life!", output)
        self.assertIn("round: 12", output)
        self.assertNotIn("WINNER", output)
        self.assertIn("CQeezCdF4mk", video)

    def test_death_on_tenth_round_does_not_award_life(self):
        state, output, _ = self.run_game(["2"] * 10, [0.8] * 9 + [0.1])
        self.assertEqual(state["overleefde_rondes"], 9)
        self.assertEqual(state["leven"], 0)
        self.assertNotIn("extra life earned", output)

    def test_invalid_input_never_counts_as_survival(self):
        state, output, _ = self.run_game(["wrong", "3"], [0.1])
        self.assertEqual(state["overleefde_rondes"], 0)
        self.assertEqual(state["ronde"], 2)
        self.assertIn("this door does not exist", output)

    def test_last_round_can_use_a_life_and_win(self):
        state, output, video = self.run_game(["1"] * 100, [0.8] * 99 + [0.1])
        self.assertEqual(state["overleefde_rondes"], 99)
        self.assertEqual(state["leven"], 8)
        self.assertIn("WINNER", output)
        self.assertNotIn("GAME OVER", output)
        self.assertIn("Aq5WXmQQooo", video)


if __name__ == "__main__":
    unittest.main()
