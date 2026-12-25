"""Cat-on-shoes one-line excuse entry.

Running this module writes the single entry line to ``entry.txt`` inside
the directory named by the ``OUTPUT_DIR`` environment variable (default
``/output``). The output directory is created when missing, the file is
left with mode 0644, and nothing is ever written inside the repository.
Standard library only.
"""

import os
import sys

# The entry itself: one sentence, kept verbatim. The cat has claimed the
# sneakers as a loafing spot, so the standup will simply have to wait for
# the blink that releases them.
ENTRY_LINE = (
    "Late to the standup because my cat is loafed on my sneakers "
    "and legally I can't move her until she blinks."
)

DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"
OUTPUT_MODE = 0o644


def resolve_output_dir():
    """Return the directory the entry file should be written into."""
    configured = os.environ.get("OUTPUT_DIR", "").strip()
    return configured or DEFAULT_OUTPUT_DIR


def write_entry(output_dir):
    """Write the entry line plus a trailing newline; return the path."""
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_LINE)
        handle.write("\n")
    os.chmod(destination, OUTPUT_MODE)
    return destination


def main():
    write_entry(resolve_output_dir())
    return 0


if __name__ == "__main__":
    sys.exit(main())
