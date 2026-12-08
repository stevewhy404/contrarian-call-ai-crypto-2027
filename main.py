"""One Razor-Sharp Contrarian Call: AI Agents and Crypto in 2027.

Writes a single contrarian 2027 prediction about AI agents and crypto
to /output/entry.txt. Deterministic: no clock, no randomness, no network.
"""

import os

ENTRY = (
    "By end of 2027, the top-earning AI agent will refuse stablecoins and "
    "take only memecoins — and agent commerce will run on memecoin rails "
    "while every ETH and SOL payment startup has shut down."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
