# SPDX-License-Identifier: MIT
"""Write one bathroom-mirror note to the grader's output file."""

import os
import stat
from pathlib import Path

# One mechanism, said the way a person would actually leave it on glass:
# a perfect survival record, coffee already on, ambitions kept honest.
NOTE = (
    "Morning, love: you've survived 100% of your worst days "
    "— coffee's on, go be mildly unstoppable."
)


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    grader_output = Path("/output")
    if grader_output.is_dir():
        return grader_output
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(NOTE + "\n", encoding="utf-8")
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
