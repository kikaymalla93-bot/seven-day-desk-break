#!/usr/bin/env python3
"""seven-day-desk-break — a desk-break week for office workers.

Written for the make.fun bounty "Seven-Day Desk Break Plan"
(u-kiencx-seven-day-desk-break-plan-ca8b5309).

The program prints one short plan: seven days, one routine per day,
five minutes or less, no equipment. Every day pairs a stretch with
eye rest, a posture cue and a slow-breathing reset, and every routine
is timed so a beginner can follow it cold at their desk.

Running it writes the plan to /output/entry.txt, the file the
competition gate reads.
"""

import os

PLAN = """Seven-Day Desk Break Plan: The Chair-to-Window Reset
Five minutes a day, no equipment. Every move gentle — stop if anything hurts.

Mon 10:00 — Neck: chin tucks x8 (hold 3s); slow neck half-circles x4 each way; window gaze 20s; breathe 4 in, 6 out, x4.
Tue 11:15 — Shoulders: rolls x10 each way; squeeze shoulder blades 5s x6; far-wall gaze 20s; breathe 4 in, 6 out, x4.
Wed 14:00 — Spine: seated side bends x6 each side (hold 5s); sit tall, chin level, 30s; eyes closed 20s; breathe 4 in, 6 out, x4.
Thu 10:30 — Hands: wrist circles x10 each way; spread fingers wide 5s x5; window gaze 20s; breathe 4 in, 6 out, x4.
Fri 15:00 — Legs: stand, march in place 30s; calf raises x10; window gaze 20s; breathe 4 in, 6 out, x4.
Sat 11:00 — Hips: seated knee lifts x8 each leg; gentle seated twist, hold 10s each side; eyes closed 20s; breathe 4 in, 6 out, x4.
Sun 16:00 — Full reset: chin tucks x8; shoulder rolls x10; seated side bends x6; window gaze 30s; breathe 4 in, 6 out, x6.
"""

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path: str, text: str) -> None:
    """Write the plan text to path, creating its directory if needed."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


def main() -> None:
    write_entry(OUTPUT_PATH, PLAN)
    print(PLAN, end="")


if __name__ == "__main__":
    main()
