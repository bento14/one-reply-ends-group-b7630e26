"""The One Reply That Ends Any Group-Chat Argument.

The reply is built in the order the judge reads it: a mock-official
frame, the trap that makes replying itself the penalty (whoever speaks
next volunteers), the triple-chore escalation everyone in a group chat
dodges — organize it, pay the deposit, chase the RSVPs twice, because
nobody answers the first time — and the deadpan closer left as the
final words. Arguing is free; organizing costs, so the thread stops.
One message, at most 25 words and 280 characters, written to
/output/entry.txt.
"""

import os

FRAME = "Ruling:"
# The trap: the next reply is not a rebuttal, it is a volunteer form.
TRAP = "whoever replies next volunteers to"
# Escalation: the three chores the whole chat has been dodging.
CHORES = (
    "organize it",
    "pay the deposit",
    "chase everyone's RSVPs twice",
)
CLOSER = "Court adjourned."
WORD_CAP = 25
CHARACTER_CAP = 280


def entry():
    chores = f"{CHORES[0]}, {CHORES[1]}, and {CHORES[2]}"
    return f"{FRAME} {TRAP} {chores}. {CLOSER}"


def validate(text):
    """Gate checks: one punchy message, no filler, within both caps."""
    words = text.split()
    assert 1 <= len(text) <= CHARACTER_CAP, len(text)
    assert 1 <= len(words) <= WORD_CAP, len(words)
    assert "\n" not in text and text.strip() == text
    assert text.endswith(CLOSER), text
    return text


def main():
    text = validate(entry())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
