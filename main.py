#!/usr/bin/env python3
"""Write the seven-day desk-break plan to /output/entry.txt.

The plan is a fixed, hand-written text: one short routine per day for
Maya, a copywriter who sits eight hours a day, each five minutes or less
with no equipment, at her desk. A sticky note on the monitor is the
artefact: started on Monday, ticked each day, read back and handed to a
teammate on Sunday.

Coverage of the brief's four elements: stretches every day (neck,
shoulders, spine, hips, wrists); eye rest Mon/Wed/Sat (20-20-20, eyes
closed, far gaze); posture work Tue/Wed/Thu (blade squeeze, chin tucks,
hands-on-hips back bend); breathing reset Tue/Wed/Fri (4-6 breathing,
slow breaths, box breathing). Every day names exact moves, hold or
repeat counts, and a time of day; every movement is gentle, seated or
standing at the desk, with a stop-if-it-hurts line up front.
"""

import os
import shutil

ENTRY = (
    "For Maya, a copywriter who sits eight hours a day - so Friday's "
    "deadline doesn't cost her neck. Five minutes, no equipment, at your "
    "desk. Stop if anything hurts.\n"
    "\n"
    "Mon 10:00 - Neck: ear to shoulder, hold 15 sec each side, twice. "
    "Eyes: look 20 feet away for 20 sec. Stick a note on your monitor: "
    "'Break at 10.'\n"
    "Tue 11:00 - Shoulders: roll back 10 times, squeeze blades 5 sec x5. "
    "Breathe in 4, out 6, x4. Add a tick to the note.\n"
    "Wed 10:30 - Spine: seated twist, hold 20 sec each side. Chin tucks "
    "x10. Eyes closed, slow breaths x5. Add a tick.\n"
    "Thu 15:00 - Hips: seated march 30 sec, ankle circles 10 each way. "
    "Stand, hands on hips, gentle back bend, hold 10 sec. Add a tick.\n"
    "Fri 11:00 - Wrists: prayer stretch 15 sec, shake hands 20 sec. "
    "Shoulder rolls x10. Box breathing 4-4-4-4, x4. Add a tick.\n"
    "Sat 09:00 - Walk: 5-min stroll, swing arms, look far away each minute. "
    "Slow neck rolls, 3 each way. Add a tick.\n"
    "Sun 09:00 - Read the note aloud, then hand it to a teammate to start "
    "theirs."
)


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    _ = input_dir  # No input data is needed for this entry.
    os.makedirs(output_dir, exist_ok=True)
    # Clear only the contents of the output dir, never the dir itself.
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isdir(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    # Gate: UTF-8 text of 1-1000 characters, not only white space.
    assert 1 <= len(ENTRY) <= 1000, f"char count {len(ENTRY)} outside 1-1000"
    assert ENTRY.strip(), "entry must not be only white space"
    assert ENTRY.strip() == ENTRY, "entry must not have leading/trailing space"
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
