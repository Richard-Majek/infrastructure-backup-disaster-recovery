#!/usr/bin/env python3
"""Offline SHA-256 example. Reads one ordinary local file; never modifies it."""
import argparse
import hashlib
import hmac
import os
import re
import stat
import sys
from pathlib import Path

def verify(path: Path, expected_sha256: str) -> bool:
    if not re.fullmatch(r"[0-9a-fA-F]{64}", expected_sha256):
        raise ValueError("Expected SHA-256 must be 64 hexadecimal characters")
    flags = os.O_RDONLY | os.O_NONBLOCK | os.O_NOFOLLOW
    fd = os.open(path, flags)
    with os.fdopen(fd, "rb") as stream:
        if not stat.S_ISREG(os.fstat(stream.fileno()).st_mode):
            raise ValueError("Only a regular file is accepted")
        digest = hashlib.sha256()
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return hmac.compare_digest(digest.hexdigest(), expected_sha256.lower())

def main() -> int:
    parser = argparse.ArgumentParser(description="Compare a local backup against a trusted SHA-256")
    parser.add_argument("file", type=Path)
    parser.add_argument("expected_sha256")
    args = parser.parse_args()
    try:
        matches = verify(args.file, args.expected_sha256)
    except (ValueError, OSError) as exc:
        print(f"Verification error: {exc}", file=sys.stderr)
        return 2
    print("SHA-256 MATCH" if matches else "SHA-256 MISMATCH")
    return 0 if matches else 1

if __name__ == "__main__":
    raise SystemExit(main())
