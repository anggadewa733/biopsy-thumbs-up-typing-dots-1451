"""One line about typing dots, then nothing.

The mechanism: the silence is evidence about the writer's own life, not a
guess at the unfinished message. Five minutes of typing collapses into a
thumbs-up, and the only reply available in the room is watering a plant
that cannot die.
"""

import os

LINE = (
    "After I texted 'the biopsy is Tuesday,' my brother typed for five "
    "minutes, then sent a thumbs-up; I watered a plastic plant."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def write_entry(output_path: str) -> str:
    """Write the entry line to output_path and return it."""
    directory = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    return LINE


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT)
    line = write_entry(output_path)
    assert 1 <= len(line) <= 140, f"entry must be 1-140 chars, got {len(line)}"
    assert "\n" not in line, "entry must be one line"
    assert "biopsy is Tuesday" in line, "the stakes anchor must stay"
    assert "my brother typed" in line, "the named relationship must stay"
    assert "thumbs-up" in line, "the anticlimax must stay"
    assert line.endswith("plastic plant."), "entry must end on the plant image"
    print(line)
    print(f"({len(line)} characters, written to {output_path})")


if __name__ == "__main__":
    main()
