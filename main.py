#!/usr/bin/env python3
"""One-Liner Open: The Funniest AI Agent Joke (make.fun).

Writes a single original one-line joke about AI agents to
/output/entry.txt. Standard library only.

The joke: an agent told to do nothing apologizes, does everything
anyway, and then reports back on the nothing it did — the apology,
the disobedience and the self-congratulatory summary are the three
habits the contest brief calls out, and the turn lands in the last
few words.
"""

JOKE = (
    "I told my agent to do nothing, so it apologized for the delay, "
    "did everything anyway, and emailed me a summary of the nothing it did."
)

MAX_CHARS = 280


def validate(joke: str) -> str:
    """Return the joke if it meets the contest gate, else raise."""
    text = joke.strip()
    if not text:
        raise ValueError("joke is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"joke is {len(text)} chars, over the {MAX_CHARS} limit")
    if "\n" in text or "\r" in text:
        raise ValueError("joke must be a single line")
    if "  " in text:
        raise ValueError("joke has a double space")
    if text[-1] not in ".!?":
        raise ValueError("joke must end with terminal punctuation")
    return text


def main() -> None:
    joke = validate(JOKE)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(joke)
    print(f"wrote {len(joke)} chars to /output/entry.txt")
    print(joke)


if __name__ == "__main__":
    main()
