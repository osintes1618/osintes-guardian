"""Offline SHA-256 evidence integrity verification."""
import argparse
import hashlib
import hmac
import json
import re
from pathlib import Path


def digest(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()


def verify(path, expected):
    if not re.fullmatch(r'[0-9a-fA-F]{64}', expected):
        raise ValueError('Expected a 64-character SHA-256 digest')
    actual = digest(path)
    return {'algorithm': 'SHA-256', 'expected': expected.lower(), 'actual': actual,
            'match': hmac.compare_digest(actual, expected.lower())}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('file', type=Path)
    p.add_argument('--expected')
    a = p.parse_args()
    try:
        result = verify(a.file, a.expected) if a.expected is not None else {'algorithm': 'SHA-256', 'actual': digest(a.file)}
    except (OSError, ValueError) as e:
        p.exit(2, f'Error: {e}\n')
    print(json.dumps(result, indent=2))
    return 0 if result.get('match', True) else 1


if __name__ == '__main__':
    raise SystemExit(main())
