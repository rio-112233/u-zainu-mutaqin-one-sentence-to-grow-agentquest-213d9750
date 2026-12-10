"""One Sentence to Grow AgentQuest -- make.fun entry.

Running this program writes the entry sentence to /output/entry.txt.
The sentence is one concrete idea for growing AgentQuest: more badge
mints and more daily check-ins.

The bounty gate requires /output/entry.txt to hold UTF-8 text of 1 to
240 characters, not only whitespace. This sentence is 186 characters
and a single sentence, so it passes the gate.
"""

import os

SENTENCE = "Let users mint a new limited badge each time they complete a 7-day check-in streak, so every daily check-in becomes visible progress toward a collectible they can only earn by returning."


def main() -> None:
    """Write the entry sentence to /output/entry.txt."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
