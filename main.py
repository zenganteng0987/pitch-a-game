"""pitch-a-game: writes the chosen one-line game pitch to entry.txt.

The pitch is a single line of at most 140 characters (kit gate:
entry.txt must hold exactly one line within the 140-character limit).
"""

import os

PITCH = (
    "In Echo Atlas, you map a city that exists only in sound \u2014 "
    "clap once and the streets flare up, then fade before your echo dies."
)

ENTRY_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


def resolve_output_dir() -> str:
    """Return the output directory from the environment, or the default."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR


def write_entry(output_dir: str) -> str:
    """Write the pitch to entry.txt inside output_dir; return the path."""
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, ENTRY_FILENAME)
    with open(path, "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")
    return path


def main() -> None:
    write_entry(resolve_output_dir())


if __name__ == "__main__":
    main()
