"""Santa's late-delivery excuse, written to /output/entry.txt."""

import os

APOLOGY = "Sorry I'm late"
CAUSE = "the reindeer unionised, demanded oat-milk breaks"
TWIST = "and Rudolph's nose got flagged as an unregistered drone"
LIMIT = 140


def build_line() -> str:
    return f"{APOLOGY} — {CAUSE}, {TWIST}."


def main() -> None:
    line = build_line()
    assert 1 <= len(line) <= LIMIT, len(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
