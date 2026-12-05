#!/usr/bin/env python3
"""Salt & Signal: a four-line game pitch for make.fun's The Hundred-Play Pitch Jam.

Writes exactly four lines to /output/entry.txt: Name, Hook (one sentence on
why it is fun), Core loop (what the player does in the first 30 seconds) and
Why replay (what makes every run different). Plain text, under 120 words and
under 800 characters. Deterministic: the same pitch every run.
"""
import os

PITCH = (
    "Salt & Signal\n"
    "Hook: You are the last lighthouse keeper on a drowned coast, and every night the sea pushes a different wreck into your light.\n"
    "Core loop: In the first 30 seconds you swing the lamp until a drifting wreck swims into its beam, then choose in one tap: haul its cargo aboard, guide its survivors home, or douse the light and let the tide take it.\n"
    "Why replay: Each night the tide deals a new coast \u2014 new wrecks, new survivors begging for opposite things, and a storm clock that runs faster every time you douse the light \u2014 so no two keepers end the season with the same lamp, ledger, or conscience.\n"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
