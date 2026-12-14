"""Verify an artifact against a trusted SHA-256 digest."""
import argparse
import hashlib
import hmac
import re

def verify(path, expected):
    if not re.fullmatch(r"[0-9a-fA-F]{64}", expected):
        raise ValueError("Expected a 64-character SHA-256 digest")
    digest = hashlib.sha256()
    with open(path, "rb") as artifact:
        for chunk in iter(lambda: artifact.read(1024 * 1024), b""):
            digest.update(chunk)
    return hmac.compare_digest(digest.hexdigest(), expected.lower())

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("artifact")
    parser.add_argument("sha256")
    args = parser.parse_args()
    try:
        valid = verify(args.artifact, args.sha256)
    except (OSError, ValueError) as exc:
        parser.exit(2, f"Verification error: {exc}\n")
    print("Verified" if valid else "Checksum mismatch")
    return 0 if valid else 1

if __name__ == "__main__":
    raise SystemExit(main())
