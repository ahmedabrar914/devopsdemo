"""Dependency-free HTTP synthetic monitoring CLI."""
import argparse
import json
import time
from urllib.request import urlopen
from urllib.error import HTTPError

def probe(url, timeout=5):
    start = time.monotonic()
    status = 0
    try:
        with urlopen(url, timeout=timeout) as response:
            status = response.status
    except HTTPError as exc:
        status = exc.code
        exc.close()
    except (OSError, ValueError):
        pass
    return {"up": int(200 <= status < 300), "status": status,
            "latency_seconds": time.monotonic() - start}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url")
    parser.add_argument("--timeout", type=float, default=5)
    args = parser.parse_args()
    if args.timeout <= 0:
        parser.error("timeout must be positive")
    result = probe(args.url, args.timeout)
    print(json.dumps(result))
    return 0 if result["up"] else 1

if __name__ == "__main__":
    raise SystemExit(main())
