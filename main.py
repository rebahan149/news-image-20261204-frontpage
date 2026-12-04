"""Entry point for the news-image-20261204 submission.

The Friday front page is rendered ahead of time by build_page.py and
committed to this repository as entry.png. At judging time the harness
only needs that image placed in its output folder, so this script copies
entry.png into the directory named by MAKEFUN_OUTPUT_DIR, falling back
to /output when the variable is unset.
"""

import os
import shutil
import sys
from pathlib import Path


def output_folder() -> Path:
    """Return the folder the harness reads the finished image from."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("/output")


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        print(f"entry image missing next to main.py: {source}", file=sys.stderr)
        return 1

    folder = output_folder()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.png"
    shutil.copyfile(source, target)

    print(f"wrote {target} ({target.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
