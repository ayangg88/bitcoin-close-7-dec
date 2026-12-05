"""Write the Bitcoin daily-close forecast without network access."""

import os
from pathlib import Path


PRICE = "$42,961"
REASON = (
    "as a weak rebound settles at the quarter retracement of the latest daily "
    "high-to-low range after a ten-percent washout."
)
ENTRY_TEXT = f"Bitcoin closes at {PRICE} on 7 December {REASON}"


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
