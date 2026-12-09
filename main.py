"""The Funniest Lazy One-Liner — make.fun bounty entry.

Writes a single original one-liner about being lazy to /output/entry.txt.
Deterministic, stdlib only, no network, no environment variables.
"""

import os

# The joke, in one line: the setup buys a robot to avoid cleaning, the
# payoff spends a whole weekend of work so the robot can avoid one step.
# Laziness outsourced to a machine, then re-insourced on the machine's behalf.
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
