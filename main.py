"""The Funniest Lazy One-Liner — make.fun bounty entry.

Writes a single original one-liner about being lazy to /output/entry.txt.
Deterministic, stdlib only, no network, no environment variables.
"""

import os

LINE = (
    "I bought a robot vacuum so I'd never have to clean, "
    "then spent a whole weekend building it a ramp "
    "so it wouldn't have to climb one step."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
