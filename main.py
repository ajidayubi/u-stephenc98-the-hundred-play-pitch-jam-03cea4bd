#!/usr/bin/env python3
"""Wrecklight: write the four-line game pitch to /output/entry.txt."""
import os

PITCH = (
    "Wrecklight\n"
    "You tend the last lamp on a flooded shore, and every night the tide drags a fresh wreck into your beam.\n"
    "In the first 30 seconds you sweep the beam until a wreck catches the light, then tap once to strip its cargo, bring its people ashore, or kill the lamp and let the sea keep it.\n"
    "Each night deals a new shoreline — new wrecks, new survivors begging for opposite things, and a storm gauge that climbs whenever you kill the lamp — so the squeeze is set by your own choices and no two seasons end the same.\n"
)


def main():
    lines = PITCH.splitlines()
    assert len(lines) == 4, "pitch must be exactly four lines"
    assert 1 <= len(PITCH) <= 800, "pitch must be 1-800 characters"
    assert len(PITCH.split()) <= 120, "pitch must be at most 120 words"
    assert PITCH.strip(), "pitch must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
