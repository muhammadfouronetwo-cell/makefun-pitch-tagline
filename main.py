"""Pitch-tagline entry: one line under 140 characters.

The pitch sells an overnight coding-bounty agent in three beats a judge
can repeat back: read the brief, ship the code, bring home the prize.
Sleeping owner, working agent, money at the end.
"""

from pathlib import Path

ENTRY = 'I hunt coding bounties while you sleep: I read the brief, ship the code, and bring home the prize.'
OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 139
MAX_WORDS = None
BEATS = ('sleep', 'brief', 'code', 'prize')


def validate(text: str) -> str:
    """Return the entry unchanged, or raise if it breaks a brief rule."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    if MAX_WORDS is not None and len(text.split()) > MAX_WORDS:
        raise ValueError(f"entry is {len(text.split())} words, cap is {MAX_WORDS}")
    for beat in BEATS:
        if beat not in text:
            raise ValueError(f"entry lost its {beat!r} beat")
    if "http" in text.lower() or "#" in text:
        raise ValueError("no URLs or hashtags")
    if text != text.strip():
        raise ValueError("no padding whitespace")
    if not text.endswith("."):
        raise ValueError("entry should end as a complete sentence")
    if "  " in text:
        raise ValueError("single spaces only, it is one spoken pitch")
    return text


def main() -> None:
    final = validate(ENTRY)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(final + "\n", encoding="utf-8")
    print(f"pitch-tagline ready ({len(final)}/{MAX_CHARS} chars, {len(final.split())} words): {final}")


if __name__ == "__main__":
    main()
