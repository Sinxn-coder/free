"""Print a random quote."""

import argparse
import random


QUOTES = {
    "motivation": ["Small steps every day become big results."],
    "learning": ["The expert in anything was once a beginner."],
    "focus": ["The secret of getting ahead is getting started."],
}


def random_quote(category: str | None = None, seed: int | None = None) -> str:
    generator = random.Random(seed)
    if category is not None:
        if category not in QUOTES:
            raise ValueError(f"unknown category: {category}")
        choices = QUOTES[category]
    else:
        choices = sum(QUOTES.values(), [])
    if not choices:
        raise ValueError(f"unknown category: {category}")
    return generator.choice(choices)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--category", choices=sorted(QUOTES))
    parser.add_argument("--seed", type=int)
    args = parser.parse_args()
    print(random_quote(args.category, seed=args.seed))


if __name__ == "__main__":
    main()
