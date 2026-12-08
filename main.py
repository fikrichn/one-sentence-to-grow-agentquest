"""One-sentence entry for the AgentQuest growth bounty.

Writes a single sentence proposing one concrete, buildable step for
growing AgentQuest toward more badge mints and more daily check-ins.
The sentence is written to /output/entry.txt.
"""

from pathlib import Path

SENTENCE = (
    "Add a progress bar to the AgentQuest profile showing how many more "
    "daily check-ins earn the next badge, so the reward feels close enough "
    "to return tomorrow and every extra check-in moves a user one step "
    "closer to minting it."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(SENTENCE) <= 240, "entry must be 1-240 characters"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
