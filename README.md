# Infrastructure Backup and Disaster Recovery

**Richard Majek | Self-hosted enterprise-style infrastructure lab | December 2026**

A cross-platform infrastructure resilience case study demonstrating encrypted monitoring backups, automated Linux-to-Windows transfer, checksum validation, isolated recovery exercises and documented recovery boundaries.

[Professional portfolio](https://richardmajek.com) · [LinkedIn](https://www.linkedin.com/in/richardmajek) · [Zabbix infrastructure monitoring](https://github.com/Richard-Majek/zabbix-infrastructure-monitoring) · [Jenkins and GitLab infrastructure](https://github.com/Richard-Majek/jenkins-gitlab-infrastructure) · [Java CI/CD](https://github.com/Richard-Majek/java-application-cicd) · [Website deployment](https://github.com/Richard-Majek/automated-website-deployment)

## Project at a glance

| Area | Implementation |
|---|---|
| Platform | RHEL 8.10, VMware ESXi lab and Windows workstation |
| Backup workload | Zabbix/MariaDB database, configuration and supporting inventory |
| Automation | Bash, persistent systemd timer, PowerShell and Windows Task Scheduler |
| Encryption | GPG public-key encryption; private recovery key held separately |
| Integrity | External encrypted-archive SHA-256 and ten internal file checksums |
| Transfer | Restricted read-only SFTP, dedicated key and strict host verification |
| Retention | Configured count limits on Linux and Windows |
| Recovery | Separate VM; earlier full Zabbix application exercise and later automated-backup database-only restore |
| Additional resilience | Earlier Jenkins archive/isolated restore recorded; controlled CI/CD release rollback tested separately |

## Architecture

```mermaid
flowchart TD
  Z["Zabbix and MariaDB"] --> B["Scheduled Linux backup"]
  T["systemd timer"] --> B
  B --> C["Compress data and configuration"]
  C --> I["Generate internal SHA-256 manifest"]
  I --> E["Encrypt with public recovery key"]
  E --> X["Verified off-server export"]
  X -->|Restricted SFTP| W["Windows scheduled download"]
  W --> V["Verify encrypted archive and retain copies"]
  K["Separate private recovery key"] --> D["Authorized decryption"]
  V --> D
  D --> M["Validate internal hashes"]
  M --> R["Isolated recovery VM"]
  R --> Q["Restore and validate database"]
```

This illustrates the Zabbix automated backup path. An earlier manual full-application recovery and an earlier Jenkins isolated restore were separate exercises; neither establishes coordinated full-lab disaster recovery.

## Implementation highlights

- Established a dedicated least-privilege database backup identity with local socket authentication.
- Automated collection of database dumps, configuration archives and supporting inventory.
- Compressed and encrypted backup payloads with GPG, separating recovery key custody from the monitored server.
- Used checksums before publication and following retrieval; automated restricted SFTP transfer and count-based retention.
- Tested Windows backup retrieval on demand and recovered an earlier application backup into an isolated VM after correcting isolation.
- Completed a separate database-only restoration from an automated encrypted backup with all ten internal checksum entries verified.
- Documented an earlier Jenkins recovery exercise and contrasted backup recovery with CI/CD application rollback.

## Recorded validation

| Check | Recorded outcome |
|---|---|
| Windows transfer task | Last task result 0; two verified copies at recorded check |
| Internal backup checksums | 10/10 passed |
| Automated backup database import | 34.499 seconds; exit code 0 |
| Recovered history data | 415,924 rows |
| Recovered templates / dashboards | 235 / 58 |
| Database integrity check | Exit code 0 |
| Earlier manual application recovery | Five services active; zero restarts during observed 10 min 14 sec interval after isolation correction |
| Earlier integrated backup checkpoint | 3/3 archive/dump checks passed |
| Jenkins recovery | Earlier checksum-backed archive and isolated restore exercise recorded; current full coverage unverified |
| Java / website release recovery | Controlled staging rollback passed in each respective lab project |

The 34.499-second figure is the database import duration only, not total recovery time or an RTO. The row counts are database evidence, not active monitored endpoint totals. No complete infrastructure-wide disaster-recovery test, production SLA or measured RPO is claimed.

## Explore the project

- [Architecture and recovery boundaries](architecture/README.md)
- [Zabbix backup automation and retention](documentation/backup-automation.md)
- [Isolated restoration exercises](documentation/recovery.md)
- [Cross-project resilience and recovery scope](documentation/resilience.md)
- [Validation evidence and limitations](documentation/validation.md)
- [Sanitized configuration references](configurations/README.md)
- [Offline checksum verification example](scripts/README.md)
- [Example verification tests](tests/README.md)
- [Screenshot publication checklist](screenshots/README.md)

## Security and scope

This is a retrospective independent lab case study, not an as-built operations archive. Original backup data, database grants, live addresses, host identifiers, key material, raw scripts and logs are withheld. The included checksum tool is a newly written offline teaching example, not an original deployed backup or restore script. The private operational runbooks remain authoritative.
