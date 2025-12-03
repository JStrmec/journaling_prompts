import csv
import random
import argparse
from pathlib import Path

PROMPT_FILE = Path(__file__).resolve().parent.parent / "resources" / "basic_prompts.csv"


def load_prompts():
    """Load prompts from the CSV file into a Python list."""
    prompts = []
    if PROMPT_FILE.exists():
        with open(PROMPT_FILE, "r", encoding="utf-8") as f:
            reader = csv.reader(f)
            for row in reader:
                if row:
                    prompts.append(row[0].strip())
    return prompts


def save_prompts(prompts):
    """Save updated prompts back into the CSV file."""
    with open(PROMPT_FILE, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        for p in prompts:
            writer.writerow([p])


def suggest_prompts(prompts, count=3):
    """Return a random selection of prompts."""
    if not prompts:
        return ["(No prompts found — add some first!)"]
    return random.sample(prompts, k=min(count, len(prompts)))


def add_prompt(prompts, new_prompt):
    """Add a new prompt only if it doesn't already exist."""
    new_prompt_clean = new_prompt.strip()
    if new_prompt_clean.lower() in (p.lower() for p in prompts):
        return False
    prompts.append(new_prompt_clean)
    save_prompts(prompts)
    return True


def main():
    parser = argparse.ArgumentParser(description="Journal Prompt Helper")
    parser.add_argument(
        "--add",
        type=str,
        help="Add a new journaling prompt (only if unique).",
    )
    parser.add_argument(
        "--count",
        type=int,
        default=3,
        help="Number of suggestions to display.",
    )

    args = parser.parse_args()

    # Load existing prompts
    prompts = load_prompts()

    # If user wants to add a prompt
    if args.add:
        success = add_prompt(prompts, args.add)
        if success:
            print("✓ Prompt added successfully.")
        else:
            print("✗ Prompt already exists. Not added.")
        return

    # Otherwise, suggest prompts
    suggestions = suggest_prompts(prompts, args.count)
    print("\nSuggested prompts:\n")
    for i, s in enumerate(suggestions, 1):
        print(f"{i}. {s}")
    print("")


if __name__ == "__main__":
    main()
