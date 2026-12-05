#!/usr/bin/env python3
"""Salt & Signal: write the four-line game pitch to /output/entry.txt."""
import os

PITCH = (
    "Salt & Signal\n"
    "You are the last keeper of a lighthouse on a drowned coast, and each night the tide shoves a fresh wreck into your beam.\n"
    "In the first 30 seconds you swing the lamp until a drifting wreck swims into its light, then tap once to haul its cargo aboard, guide its survivors home, or douse the beam and let the tide take it.\n"
    "Every night the tide deals a new coast — new wrecks, new survivors with clashing requests, and a storm clock that quickens each time you douse the light — so no two keepers finish the season with the same lamp, ledger, or conscience.\n"
)


def main():
    lines = PITCH.splitlines()
    assert len(lines) == 4, "pitch must be exactly four lines"
    assert 1 <= len(PITCH) <= 800, "pitch must be 1-800 characters"
    assert PITCH.strip(), "pitch must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
