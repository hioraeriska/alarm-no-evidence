import os
from pathlib import Path

# One line muttered to an alarm clock: a lie for tomorrow-you,
# told by someone who has no intention of getting up yet.
LATER_ME = "7:30"
ALLEGED_WAKEUP = "6:52"
LINE = (
    f"Tell {LATER_ME} me I got up at {ALLEGED_WAKEUP}, showered, and left. "
    "He'll believe you; he's had no coffee and has no evidence."
)


def write_entry() -> Path:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    return target


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
