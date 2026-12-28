# Example verification tests

[Back to project](../README.md)

Run on Linux with Python 3:

```bash
python3 -m unittest discover -s tests -v
```

Six isolated synthetic tests cover matching hash, corrupted content, invalid digest, missing file, symlink and FIFO rejection. These validate the new teaching utility only; they do not test live backup automation, encrypted payloads or actual recovery.
