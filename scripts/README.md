# Offline checksum verification example

[Back to project](../README.md)

[verify-backup.py](verify-backup.py) is a newly written Linux/Unix teaching utility. It reads a local ordinary file in chunks and compares its SHA-256 to an expected digest that must come from a trusted independent record. It does not connect to servers, encrypt, decrypt, extract, transfer, delete, prune or restore anything.

```bash
python3 scripts/verify-backup.py /path/to/local-backup.gpg EXPECTED_SHA256
```

Replace the sample arguments with an authorized local copy and its actual trusted 64-character hexadecimal digest. Run against a completed, stable copy, not an archive being written.

Exit code: 0 match, 1 mismatch, 2 invalid input or read error. The final path must be a regular file, not a symlink; parent-directory trust must be established separately. This is integrity checking only, not proof of authenticity or successful restoration.

Run the [example tests](../tests/README.md) to see success and rejection behavior using synthetic local files. No real archive or key material is needed.
