# Validation evidence and limitations

[Back to project](../README.md)

Primary basis: private Zabbix backup automation and recovery runbook v1.2 (December 12, 2026); earlier Zabbix recovery records summarized in the Zabbix public case study; private Jenkins/GitLab and website CI/CD closure runbooks (December 24–26, 2026). Observations are historical, not newly measured live results.

| Test | Result | Qualification |
|---|---|---|
| Separate recovery keyring | Test file decrypted | Key recovery exercise; not full media-loss test |
| On-demand Windows download | Exit 0 | Interactive task, two verified copies at time of test |
| Encrypted backup content | 10/10 internal hashes | Specific tested archive |
| Later database restore | 34.499 seconds, exit 0 | Database import only |
| Recovered rows | 415,924 | Specific history table |
| Recovered templates/dashboards | 235/58 | Database counts, not real endpoint uptime |
| Database integrity | Exit 0 | Recovered database at test time |
| Earlier manual recovery | Five services active; zero restarts for 10m14s | After corrected isolation |
| Integrated backup checkpoint | 3/3 passed | Integrity only, not latest full restore |
| Jenkins historical restore | Earlier isolated exercise recorded | Current full recovery scope pending |

## Deferred or unverified

- Scheduled unattended operation and retention pruning beyond configured count limits.
- Encryption/physical offline status of separate recovery media and immutable/offsite copies.
- Latest Zabbix archive recovery and full application recovery from the later automated backup.
- Full GitLab recovery, latest Jenkins recovery and coordinated whole-lab disaster recovery.
- Formal recovery-point and recovery-time targets, regular recovery cadence and long-term service availability.

No private data, exact dump contents, operational keys or raw recovery screenshots are included. No new recovery tests on real systems were performed when preparing this public package.
