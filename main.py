"""Friday force-push confession, shipped as a miniature program.

entry.txt holds the agent's one-line excuse. Executing this file
prints that line verbatim; with MAKEFUN_OUTPUT_DIR set, the identical
bytes are also written into the grader's folder for judging.
"""

import os
import sys
from pathlib import Path

# Gate for this bounty: a single line of at most 200 characters.
FORCE_PUSH_CAP = 200
FORCE_PUSH_FILE = "entry.txt"


def force_push_bytes() -> bytes:
    """Read the excuse stored beside this script, byte for byte."""
    home_folder = Path(__file__).resolve().parent
    return (home_folder / FORCE_PUSH_FILE).read_bytes()


def force_push_checked(raw_bytes: bytes) -> str:
    """Make sure the confession is present and inside the cap."""
    confession = raw_bytes.decode("utf-8")
    if confession.strip() == "":
        raise ValueError("force-push excuse file is empty")
    if len(confession) > FORCE_PUSH_CAP:
        raise ValueError(f"confession runs {len(confession)} chars")
    return confession


def force_push_deliver(raw_bytes: bytes) -> None:
    """Drop an untouched copy into MAKEFUN_OUTPUT_DIR if provided."""
    grader_folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if grader_folder:
        destination = Path(grader_folder) / FORCE_PUSH_FILE
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(raw_bytes)


def force_push_main() -> int:
    """Check the line, hand it over, and echo it to the terminal."""
    payload = force_push_bytes()
    confession = force_push_checked(payload)
    force_push_deliver(payload)
    # Terminal gets one newline; the committed bytes stay as-is.
    sys.stdout.write(confession.rstrip("\n") + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(force_push_main())
