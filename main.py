"""Write the deterministic entry for 47 Tabs, One Typo."""

import os
from pathlib import Path


ENTRY = (
    "I opened 47 tabs to fix 'teh': 46 to verify the typo wasn't load-bearing, "
    "and an Airbnb listing in case the paragraph collapses."
)


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes((ENTRY + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
