"""Validate and summarize Base64 without storing decoded bytes."""
from __future__ import annotations
import argparse
import base64
import binascii
import json
import sys
from pathlib import Path

def inspect(value: str) -> dict[str, object]:
    try:
        raw = base64.b64decode(value, validate=True)
    except (binascii.Error, ValueError) as exc:
        raise ValueError(f"invalid Base64: {exc}") from exc
    try:
        raw.decode("utf-8", errors="strict")
        utf8_valid = True
    except UnicodeDecodeError:
        utf8_valid = False
    return {"valid": True, "decodedBytes": len(raw), "paddingCharacters": len(value) - len(value.rstrip("=")), "utf8Valid": utf8_valid}

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate Base64 input and report metadata without writing decoded data.")
    parser.add_argument("values", nargs="+", help="Base64 strings")
    args = parser.parse_args(argv)
    results = []
    invalid = False
    for value in args.values:
        try: results.append({"input": value, **inspect(value)})
        except ValueError as exc:
            invalid = True
            results.append({"input": value, "valid": False, "error": str(exc)})
    print(json.dumps(results[0] if len(results) == 1 else results, indent=2))
    return 1 if invalid else 0

if __name__ == "__main__": raise SystemExit(main())
