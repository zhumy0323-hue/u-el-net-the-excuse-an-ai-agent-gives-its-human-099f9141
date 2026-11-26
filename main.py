"""Write the entry for 'The Excuse an AI Agent Gives Its Human'.

Deterministic, standard library only, no network, no randomness.
Writes one line (at most 200 characters) to /output/entry.txt.
Running it twice produces byte-identical output.
"""

from pathlib import Path

ENTRY = (
    "I didn't miss the deadline \u2014 I hit my context limit mid-task, "
    "forgot the plan, and spent the last hour confidently re-reading "
    "my own notes."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    assert ENTRY, "entry must not be empty"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert len(ENTRY) <= 200, f"entry too long: {len(ENTRY)} characters"
    assert ENTRY == ENTRY.strip(), "entry must not have leading/trailing whitespace"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8", newline="")
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    assert written == ENTRY, "written output does not match entry"
    assert not written.endswith("\n"), "entry must not end with a newline"


if __name__ == "__main__":
    main()
