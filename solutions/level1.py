#!/usr/bin/env python3
"""Solver for level1 crackme."""

from pathlib import Path
import sys

TARGET_PATH = Path(__file__).resolve().parent.parent / "targets" / "level1"
ENC_OFFSET = 0x2060
ENC_LEN = 15
KEY_OFFSET = 0x206F
KEY_LEN = 4


def solve() -> str:
    if not TARGET_PATH.is_file():
        # Fallback to current working directory target path if relative path differs
        fallback = Path("targets/level1")
        if fallback.is_file():
            target = fallback
        else:
            raise FileNotFoundError(f"Target binary not found at {TARGET_PATH}")
    else:
        target = TARGET_PATH

    with open(target, "rb") as f:
        f.seek(KEY_OFFSET)
        key = f.read(KEY_LEN)
        f.seek(ENC_OFFSET)
        enc = f.read(ENC_LEN)

    if len(key) != KEY_LEN or len(enc) != ENC_LEN:
        raise ValueError("Failed to read expected key or ciphertext bytes from binary")

    pw_bytes = bytes(enc[i] ^ key[i & 3] for i in range(ENC_LEN))
    return pw_bytes.decode("ascii")


if __name__ == "__main__":
    print(solve())
