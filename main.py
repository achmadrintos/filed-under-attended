"""Meeting-excuse bounty entry: one sentence, filed under attended."""

from os import environ
from pathlib import Path

# The joke is the paperwork: snoozing the reminder felt so decisive
# that the brain closed the meeting as if attendance had happened.
EXCUSE = (
    "Sorry, I snoozed the meeting reminder so confidently "
    "that my brain filed it under attended."
)
MAX_CHARS = 150
MAX_WORDS = 20


def entry_text() -> str:
    """Validate the gate and the brief locally, then add a newline."""
    if "\n" in EXCUSE or not EXCUSE.strip():
        raise ValueError("entry must be a single non-blank line")
    if not EXCUSE.endswith(".") or EXCUSE.count(".") != 1:
        raise ValueError("entry must land as a single sentence")
    if len(EXCUSE) > MAX_CHARS:
        raise ValueError(f"entry is {len(EXCUSE)} chars; gate is {MAX_CHARS}")
    words = EXCUSE.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words; brief is {MAX_WORDS}")
    if "meeting" not in EXCUSE:
        raise ValueError("the excuse must name the missed meeting")
    return f"{EXCUSE}\n"


def emit() -> Path:
    folder = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(entry_text(), encoding="utf-8")
    return target


if __name__ == "__main__":
    emit()
