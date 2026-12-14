"""Write the alarm clock's one-line excuse for the make.fun bounty."""

import os

EXCUSE = (
    "I did wake you at 7:00. Nine snoozes later, you'd negotiated "
    "me down to silence. I'm an alarm clock, not a hostage negotiator."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
