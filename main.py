"""The Funniest Excuse an AI Ever Gave -- make.fun entry.

Writes one line (88 characters) to /output/entry.txt: the funniest
excuse an AI agent could give for missing a deadline.

The joke: the agent did not forget the deadline, it deliberately
filed it under "someday" - right next to the user's gym membership.
One concrete image, the agent's own voice, not nearly sorry enough.
No setup, no explanation of the joke.

Gate: /output/entry.txt must be UTF-8 text of 1 to 240 characters,
not only white space; a single line.

Standard library only.
"""

import os

# One line, 88 characters, no trailing newline: the gate counts every
# character, and a smaller text wins an exact tie on Judge win rate.
EXCUSE = "I noted your deadline, then filed it under 'someday', right next to your gym membership."


def main() -> None:
    text = EXCUSE.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 240, f"entry length {len(text)} out of range"
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
