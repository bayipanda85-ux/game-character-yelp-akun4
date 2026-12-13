"""Your Game Character's One-Line Yelp Review of How You Play.

Writes one line to /output/entry.txt: the review a long-suffering game
character would leave for the player who keeps looting its corpse, parking
it in lava, and blaming the hitbox. Deterministic, no network, no input.
"""

import os

# The review in three beats: the loot habit, the AFK habit, the punchline.
# Each beat can be overridden through the environment (ENTRY_LOOT, ENTRY_AFK,
# ENTRY_PUNCHLINE) so another character can review another player; with no
# overrides it writes the default line.
LOOT = os.environ.get("ENTRY_LOOT", "He loots my corpse for swords he'll never equip")
AFK = os.environ.get(
    "ENTRY_AFK", "parks me AFK in lava to answer the door, then blames my hitbox"
)
PUNCHLINE = os.environ.get(
    "ENTRY_PUNCHLINE", "I'd haunt his save file, but he never saves"
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
MAX_CHARS = 199


def build_review() -> str:
    """Compose the one-star review from its three beats."""
    return f"★☆☆☆☆ {LOOT}, {AFK}. {PUNCHLINE}."


def validate(line: str) -> list[str]:
    """Gate rules: one non-blank line, at most 199 characters, UTF-8."""
    problems = []
    if not line.strip():
        problems.append("line is blank")
    if "\n" in line or "\r" in line:
        problems.append("line must be a single line")
    if len(line) > MAX_CHARS:
        problems.append(f"line is {len(line)} chars, over the {MAX_CHARS} limit")
    if any(ord(ch) < 32 for ch in line):
        problems.append("line contains control characters")
    line.encode("utf-8")
    return problems


def main() -> None:
    line = build_review()
    problems = validate(line)
    if problems:
        raise SystemExit("invalid entry: " + "; ".join(problems))
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
