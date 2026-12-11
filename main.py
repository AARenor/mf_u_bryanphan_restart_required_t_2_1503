"""Write the entry text for make.fun bounty u-bryanphan-restart-required-to-update-the-honest-one-38780de7."""

import os
import sys
from pathlib import Path

TEXT = "Restart required to install updates. The washing machine finished twenty minutes ago. Your paragraph did not."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    output_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
