# Base64 Payload Inspector

Strictly validate Base64 strings and report decoded byte length, padding count, and whether the bytes form valid UTF-8. Decoded data is held only in memory for inspection and is never printed or written to disk.

```powershell
python base64_payload_inspector.py aGVsbG8=
```

Requires Python 3.10+; standard library only. Invalid input returns exit code 1. Run tests with `python -m unittest discover -s tests -v`.
