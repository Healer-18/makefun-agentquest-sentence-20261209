"""One-sentence growth idea for AgentQuest (make.fun bounty).

Writes a single sentence to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt): a concrete, buildable change to the
check-in / badge loop that plausibly drives more daily check-ins and
more badge mints. Standard library only, no network, deterministic.
"""

import os

SENTENCE = (
    "Give AgentQuest a 3-day check-in streak that unlocks a limited badge "
    "variant on the member's profile, with one free make-up check-in to "
    "rescue a missed day, so members return daily to keep the streak and "
    "mint the variant."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
