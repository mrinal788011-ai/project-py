"""Practice converting binary numbers to decimal."""
import argparse
import random


def play(rounds, seed):
    rng = random.Random(seed)
    score = 0
    for i, value in enumerate(rng.sample(range(16), rounds), 1):
        while True:
            answer = input(f"{i}/{rounds}  {value:04b} in decimal? ").strip()
            try:
                guess = int(answer)
                break
            except ValueError:
                print("Enter a whole number.")
        if guess == value:
            score += 1
            print("Correct!")
        else:
            print(f"The answer was {value}.")
    print(f"Score: {score}/{rounds}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rounds", type=int, default=5, help="1 to 16 questions")
    parser.add_argument("--seed", type=int, help="repeat a challenge")
    args = parser.parse_args()
    if not 1 <= args.rounds <= 16:
        parser.error("Choose between 1 and 16 rounds.")
    try:
        play(args.rounds, args.seed)
    except (EOFError, KeyboardInterrupt):
        parser.exit(1, "\nQuiz ended early.\n")
