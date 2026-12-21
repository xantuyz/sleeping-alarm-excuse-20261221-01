"""Write one short excuse for sleeping through an alarm.

The joke is a small betrayal by an earlier self: the sleeper was
competent enough to switch the alarm off and leave a reassuring
note, but not competent enough to get up. The last sentence is the
payoff, so nothing follows it.
"""

import os
import sys
from pathlib import Path

EXCUSE = (
    "I turned it off in my sleep and left myself a note saying "
    "'handled.' Past me is a liar."
)


def output_directory():
    """Pick the output folder the grader expects.

    An explicit first argument wins, then the MAKEFUN_OUTPUT_DIR
    environment variable, then the fixed /output folder the
    competition rules name.
    """
    if len(sys.argv) > 1 and sys.argv[1]:
        return Path(sys.argv[1])
    from_env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if from_env:
        return Path(from_env)
    return Path("/output")


def check_excuse(text):
    """Refuse anything the gate would reject.

    The entry must be one non-blank line of 1 to 140 characters.
    Checking here means a careless future edit fails loudly on this
    machine instead of silently in the grader.
    """
    if not 1 <= len(text) <= 140:
        raise ValueError(f"excuse is {len(text)} characters, gate is 1-140")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must stay on one line")
    if not text.strip():
        raise ValueError("excuse must not be blank")


def main():
    check_excuse(EXCUSE)
    folder = output_directory()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    # Fixed text, fixed encoding, one trailing newline: every run
    # writes exactly the same bytes.
    target.write_text(EXCUSE + "\n", encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != EXCUSE + "\n":
        raise RuntimeError("entry.txt did not read back as written")


if __name__ == "__main__":
    main()
