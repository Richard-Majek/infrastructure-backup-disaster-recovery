# Zabbix backup automation and retention

[Back to project](../README.md)

## Linux backup flow

The recorded Bash workflow runs as a privileged collector for protected configurations while the MariaDB dump uses a dedicated least-privilege local identity. Socket-based access keeps the dump identity separate from application database access.

The encrypted payload contains a compressed database dump, configuration archive and eight supporting inventory/diagnostic files. Ten internal SHA-256 entries are recorded; an external checksum protects the encrypted archive copy. Compression, encryption, integrity checks, temporary staging and publication are separate steps.

The source monitoring VM holds the encryption public key only. Recovery private key material is held separately. A separate-keyring decryption test succeeded. The actual key files and original scripts are not included here.

## Linux scheduling and retention

| Policy | Recorded setting |
|---|---|
| Schedule | Persistent systemd calendar timer; odd calendar dates at 02:00 server-local time |
| Recent copies | 3 |
| Weekly copies | 2 |
| Monthly copies | 1 |
| Export copies | 3 |

Weekly/monthly copies represent the first verified backup for a period. The configured odd-date schedule is not an exact 48-hour interval across month boundaries. The export step precedes retention. Actual deletion beyond configured counts was not observed.

## Windows transfer automation

Windows Task Scheduler invokes a PowerShell script. The downloader enumerates export copies, skips already verified copies, downloads into temporary storage, compares SHA-256 and publishes verified files before retention.

| Control | Observed or configured |
|---|---|
| Transfer | Dedicated SSH key; strict host-key checking; restricted read-only SFTP |
| Schedule | Daily scheduled task, on-demand run tested |
| Retry | Three retries separated by 15 minutes; one-hour task timeout |
| Retention | Keep three verified copies |
| Observed task result | 0; two verified copies |

This task used an interactive account and depends on session and connectivity conditions. The SFTP restriction was not a chroot jail; other files readable by the account need independent access review. Long-term unattended reliability is not established.

## Operational sequence

Verify source job state, check archive and independently trusted hash, confirm off-server transfer, confirm encryption-key recoverability, then run an authorized isolated restoration test on a planned cadence. A successful task exit code is useful but does not alone prove recoverability.
