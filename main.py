"""Write the entry text to /output/entry.txt."""

import os

ENTRY = (
    "Alibi turns one tap into a boss-proof excuse for being late: "
    "'My goldfish hunger-struck until I read our 47-page lease aloud.' "
    "Download, arrive forgiven."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
