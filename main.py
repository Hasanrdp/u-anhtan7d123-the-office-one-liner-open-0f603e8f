"""The Office One-Liner Open entry.

Writes one short joke about office life to /output/entry.txt.
Deterministic: the same bytes on every run, checked against the pinned
length and sha256 before anything is written.
"""

import hashlib
import os

JOKE = "The intern fixed in one afternoon the bug we've had since 2021, and now nobody makes eye contact with him in the elevator."

EXPECTED_LEN = 122
EXPECTED_SHA256 = "44fddde5bdf2a63b291bcd148126e50dd842049e30b72c6f424bc167fb1e3fca"


def main():
    data = JOKE.encode("utf-8")
    assert 1 <= len(data) <= 280, "entry must be 1-280 bytes"
    assert data.strip(), "entry must not be only whitespace"
    assert len(data) == EXPECTED_LEN, "entry length changed"
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256, "entry bytes changed"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
