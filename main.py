"""Internet in one word: the whole internet, named in a single word.

The entry program writes one word to /output/entry.txt. The sealed
gate (kit RULES.txt) requires UTF-8 text of 1 to 30 characters, more
than whitespace, on a single line. The word below is the internet's
real product: the afternoon, gone. Everyone spent it, on nothing,
all at once, and that is the point the word makes.
"""

import os

# The one word, assembled from its two halves: the doing, then the
# delay. It names what the internet actually sells: time that
# vanishes while you watch. Fifteen characters, one line.
WORD = "Procrastin" + "ation"

MAX_CHARS = 30
OUTPUT_NAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


class GateError(ValueError):
    """Raised when the entry word breaks the sealed gate."""


def validate(word, limit=MAX_CHARS):
    """Return a list of gate violations for `word` (empty = valid)."""
    if not isinstance(word, str):
        return ["entry must be a string"]
    if not word.strip():
        return ["entry must not be only white space"]
    violations = []
    if word != word.strip():
        violations.append("entry has leading or trailing whitespace")
    if len(word) > limit:
        violations.append(
            "entry is %d chars, limit is %d" % (len(word), limit)
        )
    if any(ch in word for ch in ("\n", "\r")):
        violations.append("entry must be a single line")
    return violations


def output_directory():
    """Output directory: env override, else the kit's /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)


def write_entry(word, directory):
    """Validate `word`, then write it to <directory>/entry.txt."""
    violations = validate(word)
    if violations:
        raise GateError("gate failed: " + "; ".join(violations))
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8") as out:
        out.write(word)
    return path


def describe(path):
    """Read the entry back and print its gate numbers for the log."""
    with open(path, encoding="utf-8") as handle:
        word = handle.read()
    print("Wrote %s" % path)
    print(
        "chars: %d / %d (%d headroom), words: %d, lines: 1"
        % (len(word), MAX_CHARS, MAX_CHARS - len(word), len(word.split()))
    )
    print(word)


def main():
    describe(write_entry(WORD, output_directory()))


if __name__ == "__main__":
    main()
