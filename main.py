"""Technically True: The Late Excuse Open.

One line, at most 180 characters: an excuse for being late that rests
on a claim which is literally, checkably true.

The fact underneath the joke: Earth orbits the Sun at about
29.78 km/s. Over a full day that is roughly 2.57 million kilometres,
or about 1.6 million miles, travelled by everyone standing on it --
including anyone who then walks through a door ten minutes late.
The excuse simply reports the journey honestly and lets the
listener notice which part of it they are actually cross about.
"""

from pathlib import Path

# Kept as separate pieces so the arithmetic of the line stays visible:
# the apology, the verifiable distance, and the small human remainder.
APOLOGY = "Sorry I'm late:"
JOURNEY = "since yesterday I've travelled 1.6 million miles around the Sun,"
REMAINDER = "and you're cross about the final ten minutes."

LINE = f"{APOLOGY} {JOURNEY} {REMAINDER}"

OUTPUT_PATH = Path("/output/entry.txt")
CHARACTER_LIMIT = 180


def check_line(line: str) -> str:
    """Refuse to ship anything the gate would refuse.

    The line must be a single line, non-empty, and inside the limit;
    if a future edit breaks any of that, failing loudly here beats
    quietly writing an invalid entry.
    """
    if "\n" in line or "\r" in line:
        raise ValueError("the excuse must stay on one line")
    if not line.strip():
        raise ValueError("the excuse must not be blank")
    if len(line) > CHARACTER_LIMIT:
        raise ValueError(
            f"the excuse is {len(line)} characters; limit is {CHARACTER_LIMIT}"
        )
    return line


def main() -> None:
    line = check_line(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
