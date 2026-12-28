# Architecture and recovery boundaries

[Back to project](../README.md)

## Data flow and roles

| Component | Responsibility |
|---|---|
| Monitoring VM | Zabbix, MariaDB and backup automation |
| Database backup identity | Restricted local database reads |
| Root-run collector | Collect protected configuration and supporting inventory |
| GPG public key | Encrypt payload without a recovery private key on source server |
| SFTP export | Provide verified encrypted copies through restricted read-only access |
| Windows workstation | Scheduled retrieval, checksum comparison and bounded retention |
| Separate key custody | Authorized decryption; recovery key held away from source VM |
| Isolated recovery VM | Restore and check data without activating live monitoring services unnecessarily |

The source server and separate off-server copy are different failure domains within the lab. Off-server does not automatically mean offsite, offline or immutable. The recovery drive's encryption and long-term offline status were not independently verified.

## Recovery distinctions

```mermaid
flowchart TD
  B["Backup integrity"] --> H["Checksum match"]
  H --> R["Isolated restore"]
  R --> D["Database checks"]
  D --> A["Application recovery if in scope"]
  A --> F["Service validation"]
  C["CI/CD candidate"] --> L["Previous release rollback"]
```

The CI/CD path is not an archive restore. Verified backup checks, successful database restoration, full application recovery and release rollback answer different questions. None alone establishes whole-lab recoverability.
