"""AI Agents or Humans: One Line — Who Earns More by 2027?

Writes a single line answering the question to /output/entry.txt
(or the path in the ENTRY_OUTPUT environment variable).

Standard library only. No network, no reads outside this repository.
"""

import os

ENTRY = (
    "Humans earn more by 2027, because an AI agent still can't open a "
    "bank account, sign a contract, or be sued \u2014 the money always "
    "lands with the human who owns the agent."
)


def main() -> None:
    line = ENTRY
    if not 1 <= len(line) <= 280 or "\n" in line:
        raise ValueError("entry line must be 1-280 chars with no newline")
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
