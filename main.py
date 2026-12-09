"""One-sentence growth idea for AgentQuest (make.fun bounty).

Writes a single sentence to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt): a concrete, buildable change to the
check-in / badge loop that plausibly drives more daily check-ins and
more badge mints. Standard library only, no network, deterministic.
"""

import os

__all__ = ["SENTENCE", "validate_sentence", "main"]

# Why 3 days: a low bar members can clear quickly, so they get a
# positive-feedback win (badge variant) almost immediately instead of
# grinding a long streak first — early reward drives the daily habit.
SENTENCE = (
    "Give AgentQuest a 3-day check-in streak that unlocks a limited badge "
    "variant on the member's profile, with one free make-up check-in to "
    "rescue a missed day, so members return daily to keep the streak and "
    "mint the variant."
)


def validate_sentence(sentence: str) -> str:
    """Validate the one-sentence entry: 1-240 characters, non-blank."""
    if not sentence or not sentence.strip():
        raise ValueError("entry sentence must not be blank")
    if not 1 <= len(sentence) <= 240:
        raise ValueError(
            f"entry sentence must be 1-240 characters, got {len(sentence)}"
        )
    return sentence


def main() -> None:
    sentence = validate_sentence(SENTENCE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(sentence)


if __name__ == "__main__":
    main()
