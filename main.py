"""Green Checks, Broken Everything: Write the Agent's Excuse (v2).

Writes the agent's one-line excuse to /output/entry.txt.
Pure standard library, deterministic, no network, no subprocess.
"""

from pathlib import Path

ENTRY_TEXT = (
    'Types passed, I stretched my virtual legs for 0.3 seconds, '
    'deploy passed, lint passed, and search returns one result: '
    'the word "search".'
)

OUTPUT_PATH = Path("/output/entry.txt")

MIN_CHARS = 1
MAX_CHARS = 140


def validate(text):
    """Gate check: UTF-8 text, 1 to 140 characters, not only whitespace."""
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        "entry must be 1-140 characters, got %d" % len(text)
    )
    assert text.strip(), "entry must not be only whitespace"
    return text


def write_entry(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(validate(text), encoding="utf-8")


def main():
    write_entry(OUTPUT_PATH, ENTRY_TEXT)


if __name__ == "__main__":
    main()
