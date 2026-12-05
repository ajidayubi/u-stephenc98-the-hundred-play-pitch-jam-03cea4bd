#!/usr/bin/env python3
"""Write the four-line game pitch to /output/entry.txt."""
import os

PITCH = (
    "Tidekeeper\n"
    "You keep the last lamp on a drowned coast, and every night the sea drags a new wreck into your beam.\n"
    "In your first thirty seconds you swing the light until a wreck drifts into it, then tap once to strip its cargo, bring its survivors ashore, or kill the lamp and leave it to the tide.\n"
    "Each night deals a different shore, different survivors begging for opposite things, and a storm that bears down harder every time you kill the lamp, so no two keepers end a season with the same light, ledger, or conscience.\n"
)


def main():
    lines = PITCH.splitlines()
    assert len(lines) == 4, "pitch must be exactly four lines"
    assert 1 <= len(PITCH) <= 800, "pitch must be 1-800 characters"
    assert all(line.strip() for line in lines), "no pitch line may be blank"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
