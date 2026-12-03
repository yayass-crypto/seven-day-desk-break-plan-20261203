#!/usr/bin/env python3
"""Seven-day-desk-break-plan entry for make.fun.

Competition: Seven-Day Desk-Break Plan
(u-kiencx-seven-day-desk-break-plan-ca8b5309)

The program writes one short text, a day-by-day seven-day desk-break
plan for office workers, to /output/entry.txt.

The plan: unlock one area a day, five minutes each, no equipment.
Each day names its time in the workday, the exact moves with reps or
hold seconds, and the strain it fixes: Day 1 neck (screen neck),
Day 2 shoulders (hunched shoulders), Day 3 eyes (tired eyes),
Day 4 spine (mid-back), Day 5 wrists (typing strain), Day 6 hips
and legs (stiff hips), Day 7 a full reset — box breathing plus the
favourite move from each day. Every day runs well under five minutes
(Day 7 is the longest at about four minutes: box breathing 4 rounds
at 16 seconds each plus six favourite moves at 30 seconds each),
every move is gentle and done seated or standing at a desk, and a
beginner can follow the list cold. The plan is 950 characters.
"""

import os

PLAN = (
    "SEVEN-DAY DESK-BREAK PLAN \u2014 unlock one area a day. "
    "Five minutes each, no equipment.\n"
    "Day 1 Neck, 09:30: chin tucks x10; ear-to-shoulder hold 20s each "
    "side; slow neck rolls x5 each way. Frees screen neck.\n"
    "Day 2 Shoulders, 10:00: shoulder rolls x10 each way; blade squeeze "
    "hold 5s x8; arm circles x10 each way. Unhunches shoulders.\n"
    "Day 3 Eyes, 11:00: look 20 feet away 20s x6; slow blinks x10; "
    "cup palms over closed eyes 30s. Rests tired eyes.\n"
    "Day 4 Spine, after lunch: seated twist hold 20s each side; "
    "chair cat-cow x8; stand and reach up, hold 20s. Wakes the mid-back.\n"
    "Day 5 Wrists, 15:00: prayer stretch hold 20s; wrist circles x10 "
    "each way; finger spreads x10. Eases typing strain.\n"
    "Day 6 Hips & legs, 16:00: seated march x20; ankle circles x10 "
    "each way; standing calf raises x12 slow. Frees stiff hips.\n"
    "Day 7 Full reset, before log-off: box breathing 4-4-4-4 x4 rounds; "
    "then your favourite move from each day, 30s each. "
    "Ends the week loose and calm."
)

MAX_CHARS = 1000


def main() -> None:
    text = PLAN.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Echo the entry so the run log shows exactly what was graded.
    print(f"entry ({len(text)} chars): {text}")


if __name__ == "__main__":
    main()
