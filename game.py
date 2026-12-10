"""Three Doors — a four-round terminal survival game."""

import argparse
import random
import sys
import time
import webbrowser

MAX_ROUNDS = 4
DEATH_CHANCE = 0.33
LOSE_VIDEO = "https://youtu.be/CQeezCdF4mk"
WIN_VIDEO = "https://youtu.be/Aq5WXmQQooo"


def style(text, color):
    if sys.stdout.isatty():
        return f"\033[{color}m{text}\033[0m"
    return text


def show_doors(round_number):
    print(style(f"\n  ROUND {round_number} / {MAX_ROUNDS}", "36"))
    print("  +-------+   +-------+   +-------+")
    print("  |       |   |       |   |       |")
    print("  |   1   |   |   2   |   |   3   |")
    print("  |     o |   |     o |   |     o |")
    print("  +-------+   +-------+   +-------+\n")


def play():
    """Return 'win', 'lose', or 'quit'; invalid choices never use a round."""
    print(style("\n  THREE DOORS", "1;36"))
    print("  Choose a door. Survive four rounds.")
    print("  Each door has a 33% chance of death. Q to quit.")

    for round_number in range(1, MAX_ROUNDS + 1):
        show_doors(round_number)
        while True:
            try:
                choice = input("  Choose [1 / 2 / 3 / Q]: ").strip().lower()
            except (EOFError, KeyboardInterrupt):
                print("\n  Game closed. See you next time!")
                return "quit"
            if choice == "q":
                print("  Game closed. See you next time!")
                return "quit"
            if choice in ("1", "2", "3"):
                break
            print(style("  That door does not exist. Try 1, 2, or 3.", "33"))

        if random.random() < DEATH_CHANCE:
            print(style(f"\n  GAME OVER — you died in round {round_number}.", "1;31"))
            print(f"  Rounds survived: {round_number - 1} / {MAX_ROUNDS}")
            return "lose"

        print(style("  You survived!", "32"))

    print(style(f"\n  WINNER — all {MAX_ROUNDS} rounds survived!", "1;32"))
    return "win"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--no-video", action="store_true", help="Do not open YouTube")
    parser.add_argument("--no-delay", action="store_true", help="Skip the video delay")
    args = parser.parse_args()
    result = play()
    if result != "quit" and not args.no_video:
        print("\n  Opening your result video in the browser...")
        if not args.no_delay:
            time.sleep(3)
        webbrowser.open(WIN_VIDEO if result == "win" else LOSE_VIDEO)


if __name__ == "__main__":
    main()
