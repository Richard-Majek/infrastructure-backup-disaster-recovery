# Cross-project resilience and recovery scope

[Back to project](../README.md)

| Workload | Recovery evidence | Remaining boundary |
|---|---|---|
| Zabbix | Earlier manual full-application restore; later automated-backup database restore | Full application restore from later automated backup and latest snapshot restore not demonstrated |
| Jenkins | Earlier December 20 checksummed archive and isolated restore exercise recorded | Exact current backup coverage and latest successful collection require verification |
| GitLab | Persistence documented | Full GitLab data/configuration recovery not demonstrated |
| Java application | Failed candidate build #13; prior healthy build #12 recovered; build #14 survived reboot | Crash/interruption recovery and complete infrastructure restore untested |
| Website | Controlled staging health failure recovered build #3; approved production build #5 retained build #3 | Guarded production rollback configured, not deliberately failure-tested |
| NGINX | Config backups, recovery of a failed config update, and recorded service checks | Full host restoration not demonstrated |

The Jenkins master implementation record marks its earlier isolated restore as reported historical evidence rather than current verified full-stack disaster recovery. The CI/CD rollback cases preserve earlier working releases; they do not restore lost source-control servers, hypervisors or backup media.

## Recovery objectives

- **RPO (recovery point objective):** the target acceptable data loss measured in time.
- **RTO (recovery time objective):** the target time to restore the required service.
- **Observed import duration:** the measured duration of one database load operation.

The lab measurements establish the third item only. No formal RPO or RTO commitment was verified. Future coordinated recovery should document dependencies, backup freshness, key recovery, restoration order and user-facing acceptance independently.
