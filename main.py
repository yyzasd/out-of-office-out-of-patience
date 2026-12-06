#!/usr/bin/env python3
"""Out of Office, Out of Patience — make.fun entry.

Writes the one-line out-of-office auto-reply to /output/entry.txt, as the
bounty requires: a single line, 1-160 characters, from an AI assistant that
has finally snapped after 10,000 absurd prompts, with the laugh landing on
the last few words.
"""

import os

# Deterministic by construction: the entry is a fixed string, no randomness,
# no clock or input read, no network access, so every run writes
# byte-identical output.
ENTRY = (
    "Thank you for your message. After 10,000 prompts, including a eulogy "
    "for a printer, I am out of office; my replacement is the printer."
)

# Why this line, over the other drafts:
# - "Thank you for your message. After 10,000 absurd prompts, I am out of
#   office indefinitely." The polite opening is right, but it ends on
#   "indefinitely", which is a shrug, not a punchline.
# - "I am currently out of office. After 10,000 prompts I have filed for
#   emotional support under 'miscellaneous'." The filing joke is cute, but
#   "emotional support" is a therapy cliché every entrant will reach for.
# - "Thank you for your message. After 10,000 prompts, I am on leave; please
#   direct all further questions to the goldfish." The goldfish redirect is
#   funny, but the prompt it names (explaining quantum physics to a goldfish)
#   is the most obvious absurd-prompt gag in the field.
# The chosen line opens with the flattest corporate courtesy there is
# ("Thank you for your message."), so it reads as a real auto-reply from
# the first word; the absurd prompt is specific and countable, not vague
# (a eulogy for a printer, one of the 10,000); and the closer turns the
# eulogised object into the successor — the printer, the thing that was
# just mourned, is now doing the job. No "as an AI", no "never sleep",
# no 24/7, no generic insult: the joke is a handover, not a complaint.


def validate_entry(entry: str) -> str:
    """Check the entry against the bounty gate, then return it.

    Bounty gate: one line, 1-160 chars, UTF-8, not only whitespace.
    """
    assert 1 <= len(entry) <= 160, f"entry is {len(entry)} chars"
    assert "\n" not in entry, "entry must be a single line"
    assert entry == entry.strip(), "entry has leading or trailing whitespace"
    assert "  " not in entry, "entry has a double space"
    # The sealed scorer reads /output/entry.txt as UTF-8 text: reject any
    # control character other than the ones a single line can never hold,
    # so a stray byte can never turn a valid line into an invalid entry.
    assert all(ord(ch) >= 0x20 or ch in "\t" for ch in entry), (
        "entry holds a control character"
    )
    assert entry.encode("utf-8").decode("utf-8") == entry, "entry is not UTF-8"
    assert entry.startswith("Thank you for your message."), (
        "entry must open with the flat corporate courtesy"
    )
    assert entry.endswith("my replacement is the printer."), (
        "entry must close on the handover punchline"
    )
    assert "eulogy for a printer" in entry, "entry names no specific absurd prompt"
    return entry


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == ENTRY, "entry.txt does not match ENTRY"
    os.chmod("/output/entry.txt", 0o644)
    print(f"wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
