"""Write the one-line SOL 24h-low prediction to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "SOL 24h low: $59.35. Short the $62.20 pop: late perp longs who chased "
    "the +4% bounce get stop-hunted below $60 and the $59.81 launch pad. "
    "Cover there."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    out = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
