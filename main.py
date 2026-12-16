#!/usr/bin/env python3
"""2 A.M. Bank Text: One Liner entry.

Brief: funniest single one-line text a bank account sends its owner at
2 A.M. after an impulse purchase, under 180 characters (gate: 1-179),
in the account's own voice. Judge weighs: bank-text fit, comedic punch,
specificity, surprise, voice/length.

Three original candidates drafted in-session:
1. "2:04 a.m. - $38.17 to CRYSTALPALMREADINGS.COM. Balance: $6.42. She
   promised a mysterious stranger would empty your wallet. Hi."
   CHOSEN: exact time, odd-cent amount, named merchant and drained
   balance ground it; the fortune comes true in the last word, with the
   account itself as the mysterious stranger - surprise that stays true
   to a bank text, tightest punch per character.
2. "Alert: $19.99 'Premium Silence' subscription renewed at 2:00 a.m.
   Balance $3.08. For $2 more I could stop judging you, but you can't
   afford it."
   Rejected: judging-bank angle is well worn, the upsell twist needs a
   second beat to land, and it reads more like a subscription notice
   than an impulse purchase.
3. "2:11 a.m.: $27.44, gas-station sushi. Balance $9.16. I've notified
   your stomach; it has filed a dispute."
   Rejected: dispute twist is bank-true and funny, but gas-station sushi
   is a familiar late-night trope and the stomach-as-claimant turn is
   less surprising than candidate 1's self-reveal.
"""

import os

ENTRY = (
    "2:04 a.m. \u2014 $38.17 to CRYSTALPALMREADINGS.COM. "
    "Balance: $6.42. She promised a mysterious stranger "
    "would empty your wallet. Hi."
)


def check(entry: str) -> str:
    """Enforce the gate locally: one line, 1-179 characters, real text."""
    if not 1 <= len(entry) <= 179:
        raise ValueError(f"entry is {len(entry)} chars, gate is 1-179")
    if "\n" in entry or not entry.strip():
        raise ValueError("entry must be one non-blank line")
    return entry


def main() -> None:
    entry = check(ENTRY)  # 126 characters, comfortably under the cap
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(entry)


if __name__ == "__main__":
    main()
