"""Mapfold Tactics - entry writer for The Hundred-Play Pitch Jam.

Writes a single 4-line game pitch (Name / Hook / Core loop / Why replay)
to /output/entry.txt. Deterministic, standard library only, no network.
"""

import os

PITCH_LINES = [
    "Name: Mapfold Tactics",
    "Hook: Command an army drawn on a single sheet of paper, moving units "
    "by physically folding the map to bring distant front lines together.",
    "Core loop: Issue written orders, fold paper to connect troop positions, "
    "resolve battles by overlapping hand-drawn unit icons, then unfold to "
    "survey casualties.",
    "Why replay: Terrain, unit icons, and fold lines randomize each campaign; "
    "completing a battle journal unlocks new paper textures that change "
    "movement rules, encouraging 100 distinct wars.",
]

OUTPUT_PATH = "/output/entry.txt"


def build_pitch():
    """Join the four pitch lines into the final entry text."""
    return "\n".join(PITCH_LINES) + "\n"


def validate_pitch(text):
    """Entry must be 1-800 characters and exactly 4 lines."""
    if not 1 <= len(text) <= 800:
        raise ValueError("pitch must be 1-800 characters, got %d" % len(text))
    if len(text.strip().splitlines()) != 4:
        raise ValueError("pitch must be exactly 4 lines")


def write_entry(text):
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    return len(text)


def main():
    pitch = build_pitch()
    validate_pitch(pitch)
    size = write_entry(pitch)
    print("Wrote %s (%d characters)" % (OUTPUT_PATH, size))


if __name__ == "__main__":
    main()
