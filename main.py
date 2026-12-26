# SPDX-License-Identifier: MIT
"""Wordless Standoff: Robot Vacuum vs. One Stubborn Sock.

Writes the entry picture to /output/entry.png. The picture was made
with an image model from the prompt recorded in README.md, as the
competition rules allow; this program simply copies it out.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "picture.jpg"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(source, target)
    assert target.stat().st_size <= 1_048_576, "entry picture over 1 MiB cap"


if __name__ == "__main__":
    main()
