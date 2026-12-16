#!/usr/bin/env python3
"""Cold email formula any sales team can send.

Writes the reusable cold email formula to /output/entry.txt.
Standard library only, deterministic: the same bytes every run.
"""
import os

ENTRY = """SUBJECT (pick one):
1. [Company]'s [page/process] is costing [metric]
2. How [peer company] cut [pain] by [number]
3. [Result] in [timeframe], [First name]?

Hi [First name],

Saw [Company] [trigger: just launched ___ / is hiring ___ / changed ___]. That's usually when [pain] starts costing [team] [metric]. [Peer company] fixed it with [product in 5 words] — [measurable result], without [usual cost or hassle].

Want a 3-line example mapped to [Company]'s [process]? Reply "send" and I'll share it today. No call, no deck.

[Your name]

FOLLOW-UP (day 3):
Hi [First name], I drafted that example anyway: [one concrete finding + number]. Want the full version, or should I close the loop?

Fill rule: one real trigger, one pain, one peer number. If a bracket needs guessing, cut the line."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
