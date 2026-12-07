#!/usr/bin/env python3
"""Quick CLI encoder/decoder for CTF payloads (b64, hex, url, html, rot13)."""

import argparse
import base64
import codecs
import html
import sys
import urllib.parse


TRANSFORMS = {
    "b64": (
        lambda s: base64.b64encode(s.encode()).decode(),
        lambda s: base64.b64decode(s.encode()).decode("utf-8", errors="replace"),
    ),
    "hex": (
        lambda s: s.encode().hex(),
        lambda s: bytes.fromhex(s.strip()).decode("utf-8", errors="replace"),
    ),
    "url": (
        lambda s: urllib.parse.quote(s, safe=""),
        lambda s: urllib.parse.unquote(s),
    ),
    "html": (
        lambda s: html.escape(s, quote=True),
        lambda s: html.unescape(s),
    ),
    "rot13": (
        lambda s: codecs.encode(s, "rot_13"),
        lambda s: codecs.decode(s, "rot_13"),
    ),
}


def main() -> int:
    parser = argparse.ArgumentParser(description="Quick CTF encoder/decoder")
    parser.add_argument("format", choices=sorted(TRANSFORMS), help="Encoding format")
    parser.add_argument("-d", "--decode", action="store_true", help="Decode instead of encode")
    parser.add_argument("text", nargs="?", help="Input text (reads stdin if omitted)")
    args = parser.parse_args()

    data = args.text if args.text is not None else sys.stdin.read().rstrip("\n")
    fn = TRANSFORMS[args.format][1 if args.decode else 0]
    try:
        print(fn(data))
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
