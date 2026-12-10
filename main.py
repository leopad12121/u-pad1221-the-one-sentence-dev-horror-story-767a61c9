"""Write a one-sentence developer horror story to /output/entry.txt.

The story is told by the backup itself: it ran every night for 412 days,
and on the morning it was needed, the restore reported success on an empty
database. One sentence, no setup it does not need.
Deterministic: the same single line on every run.
"""

import os
from pathlib import Path

STORY = "I am the backup that ran every night for 412 days, and the morning we needed it, the restore reported success on an empty database."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(STORY, encoding="utf-8")


if __name__ == "__main__":
    main()
