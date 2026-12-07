#!/usr/bin/env python3
"""Write one calm, cheerful GPS line for a completely lost driver.

Pure standard library. The grader runs this program with a read-only
working area, so the only file it creates is entry.txt inside the
chosen output directory.
"""

import argparse
import os
from pathlib import Path

LINE = (
    "In 800 metres, turn left. You are now 47 minutes from home, up "
    "from 12 — enjoy your complimentary tour of everywhere else."
)


def choose_output_dir(cli_value):
    """Pick /output when present, else the requested or local folder."""
    if Path("/output").is_dir():
        return Path("/output")
    if cli_value:
        return Path(cli_value)
    env_value = os.environ.get("OUTPUT_DIR")
    if env_value:
        return Path(env_value)
    return Path(__file__).resolve().parent / "output"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", default=None)
    args = parser.parse_args()

    # Gate check: exactly one non-empty line within 1..200 characters.
    assert "\n" not in LINE and LINE.strip()
    assert 1 <= len(LINE) <= 200

    out_dir = choose_output_dir(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    tmp = out_dir / ".entry.txt.tmp"
    try:
        with tmp.open("w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE + "\n")
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp, target)
    finally:
        if tmp.exists():
            tmp.unlink()
    os.chmod(target, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
