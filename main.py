"""Cat out-of-office auto-reply entry for make.fun.

The bounty asks for the funniest out-of-office auto-reply a cat
leaves while its owner is on vacation, in at most 200 characters
on a single line. The joke should sound unmistakably feline:
territorial, unimpressed, and motivated almost entirely by treats.
"""

from pathlib import Path

ENTRY = (
    "Out of office: my human is on vacation, so I'm in charge. "
    "I've knocked your email off the desk, scheduled naps at 9, 11, "
    "and now, and will reply once the treat jar is refilled. asdkfj"
)

MAX_CHARS = 200


def validate(entry: str) -> None:
    """Check the entry against the bounty constraints."""
    assert entry, "entry must not be empty"
    assert entry == entry.strip(), "no leading/trailing whitespace"
    assert "\n" not in entry, "entry must be a single line"
    assert "\r" not in entry, "entry must be a single line"
    assert len(entry) <= MAX_CHARS, (
        f"entry is {len(entry)} chars, cap is {MAX_CHARS}"
    )


def write_entry(entry: str) -> Path:
    """Write the entry, preferring /output and falling back locally."""
    try:
        output_dir = Path("/output")
        output_dir.mkdir(parents=True, exist_ok=True)
        path = output_dir / "entry.txt"
        path.write_text(entry + "\n", encoding="utf-8")
        return path
    except OSError:
        output_dir = Path("output")
        output_dir.mkdir(parents=True, exist_ok=True)
        path = output_dir / "entry.txt"
        path.write_text(entry + "\n", encoding="utf-8")
        return path


def main() -> None:
    validate(ENTRY)
    path = write_entry(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars, written to {path})")


if __name__ == "__main__":
    main()
