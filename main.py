"""One-line entry: the coffee machine's excuse for being slow on Monday."""

import os

MAX_CHARS = 160


def main() -> None:
    """Validate entry.txt beside this file and copy it to /output."""
    repo_dir = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(repo_dir, "entry.txt"), encoding="utf-8") as f:
        line = f.read().strip()
    if not line:
        raise ValueError("entry.txt is empty; expected one line")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line, found a line break")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    if line[-1] not in ".!?":
        raise ValueError("entry must end with sentence punctuation")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"{len(line)}/{MAX_CHARS}: {line}")


if __name__ == "__main__":
    main()
