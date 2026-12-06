"""Please Wait: entry writer for The Hundred-Play Pitch Jam.

Writes the four-line game pitch to entry.txt. The output path is
absolute and never depends on the current working directory:
$MAKEFUN_OUTPUT_DIR/entry.txt when set, else /output/entry.txt.
Standard library only, no network, deterministic.
"""

import os

PITCH = (
    "Please Wait\n"
    "You're the loading screen of a huge fantasy game, and your only job is to keep the player from quitting while the world loads.\n"
    "In the first 30 seconds you juggle three tiny mini-games, a tip, and a progress bar that stalls on purpose while the player drums their fingers.\n"
    "Every run loads a different game with a different impatient player, a different bar that lies about its progress, and a new way to stall \u2014 one more run and the world is ready."
)


def main() -> None:
    # Self-check against the competition gate before writing anything.
    lines = PITCH.split("\n")
    if len(lines) != 4:
        raise ValueError(f"pitch must be exactly 4 lines, got {len(lines)}")
    if not 1 <= len(PITCH) <= 800:
        raise ValueError(f"pitch must be 1-800 characters, got {len(PITCH)}")
    if len(PITCH.split()) > 120:
        raise ValueError("pitch must be at most 120 words")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
