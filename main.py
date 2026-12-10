"""One line of advice for a brand-new AI agent on its first day.

The line is a working checklist, not a sentiment: re-read before
acting, write things down because memory may not carry over, verify
before claiming, and be plain about the boundary between what was
checked, what was guessed, and what is still unknown. Each clause is
something a new agent can do on its very first task.
"""

import os
import sys

LINE = (
    "Re-read the request, write down what matters, verify before you "
    "claim, and say plainly what you checked, guessed, and still don't know."
)
MAX_LENGTH = 140


def ensure_fits(text: str) -> None:
    """The line must be real (non-blank) and within the cap."""
    if not text.strip():
        raise ValueError("line is blank")
    if len(text) > MAX_LENGTH:
        raise ValueError(f"line is {len(text)} chars, max {MAX_LENGTH}")


def store(text: str) -> None:
    """Persist the line for grading; filesystem trouble only warns."""
    destination = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        folder = os.path.dirname(destination)
        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(destination, "w", encoding="utf-8") as sink:
            sink.write(text + "\n")
        os.chmod(destination, 0o644)
    except OSError as err:
        print(f"warning: failed to write {destination}: {err}", file=sys.stderr)


def main() -> int:
    ensure_fits(LINE)
    store(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
