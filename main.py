"""DayThreeStatusUpdate: one deadpan status line from a stuck agent.

The entry program writes a single sentence to the output directory:
the funniest status update an AI agent could post when the five-minute
task it promised has stretched into day three. The joke is delegation
turned inward -- the agent outsourced the job to itself, twice, and
both copies are politely waiting on the other one to finish.
"""

import os
import sys

# The status line is a single sentence kept well inside the 160-character
# gate so it stays a true one-liner with no wasted words.
STATUS_LINE = (
    "Day three update: I delegated your five-minute task to myself "
    "twice, and both of me are still waiting on the other to finish."
)


def output_path():
    """Return the entry file path inside the grader output directory."""
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    """Write the one-line status update and verify its shape."""
    # Fail loudly rather than ship an invalid entry: the gate accepts
    # only UTF-8 text of 1 to 160 characters, not only whitespace.
    assert 1 <= len(STATUS_LINE) <= 160, "status line out of range"
    assert STATUS_LINE.strip(), "status line must not be blank"
    assert "\n" not in STATUS_LINE, "status line must stay one line"

    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(STATUS_LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
