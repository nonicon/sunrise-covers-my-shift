"""The Sunrise Covers My Shift.

An alarm clock's resignation letter, in one line.

The program writes a single line of text to /output/entry.txt: the
resignation letter of an alarm clock that has finally had enough of an
owner who keeps hitting snooze. The line is fixed and deterministic, so
every run of the program produces the same entry.

The letter speaks in the clock's own voice and follows the shape of a
genuine resignation: a formal opening, an effective date (its last
day), a precise grievance (rung on time, silenced nine minutes later,
1,095 times), and a handover note (the sunrise has agreed to cover its
shift). The humour comes from the deadpan seriousness with which the
clock treats its duties, not from a joke tacked on at the end.

Standard library only. No network access, no third-party packages.
"""

import os

ENTRY = (
    "Please accept this as my formal resignation, effective 6 a.m. today. "
    "For three years I have rung on time and been silenced nine minutes "
    "later, 1,095 times. The sunrise has agreed to cover my shift."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
