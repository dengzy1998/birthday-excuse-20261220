"""The Funniest One-Line Excuse for Forgetting a Birthday — entry writer.

Why this line: the sampled field is saturated with remembering at
3 a.m., in the shower, on a hand that then gets washed, and with
delegating the job to a future self who betrays the speaker. Those
registers are crowded, so this entry takes a different human failure:
perfectionism dressed up as politeness. The speaker remembers early,
at 9:04, then spends eleven hours polishing the birthday text — the
number is the consequence, because eleven hours of polishing is
exactly what pushes the send time past midnight. The final beat
reinterprets the delay: not carelessness but manners, and the speaker
wakes up congratulating himself on them, one day late. Three stages
escalate (remembered, polished, refused to send), the mechanism is
self-consistent (a text can always be one word funnier, and midnight
always feels too rude), and the punch — pride in the manners that
caused the miss — is not guessable from the setup. The excuse stays
human because everyone has polished a message past the moment it was
for, and it stays original because the villain is good manners.
"""

import os
import stat
from pathlib import Path

ENTRY = (
    "I remembered at 9:04, spent 11 hours polishing your birthday "
    "text, decided midnight was too rude to send it, and woke "
    "congratulating myself on my manners — one day late."
)


def validate(text: str) -> str:
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be blank")
    return text


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(validate(ENTRY), encoding="utf-8")
    target.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
