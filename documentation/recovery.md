# Isolated restoration exercises

[Back to project](../README.md)

## Exercise A — Earlier manual full-application recovery

The earlier manual encrypted Zabbix backup was restored into a separate recovery VM using matching historical package versions. An initial startup was not fully isolated: isolation was corrected before the service validation was repeated. The recovered application and dashboard were checked, five services were active and no restarts were observed during a 10-minute-14-second interval. The recovery VM was shut down afterward.

An earlier measured database import lasted about 24 seconds and restored 165,482 rows across three history tables. This is a specific import observation, not an end-to-end RTO.

The test is evidence of the recorded application recovery, not proof of zero network traffic before the isolation correction.

## Exercise B — Later automated encrypted backup database-only restore

1. Authorized recovery workstation decrypted the encrypted backup using the separately held recovery key.
2. All ten internal SHA-256 entries passed; the compressed database dump was transferred to a separate isolated recovery VM.
3. The dump hash and gzip integrity were checked. The VM used restricted communication, no default route in the temporary recovery profile, and masked monitoring/web application services.
4. Database data was imported into a separate recovery database rather than overwriting the original live database. The recorded procedure adjusted the target database references for this particular dump.
5. Schema metadata, history data, template and dashboard counts, and database integrity were checked.

| Result | Observed value |
|---|---|
| Internal hashes | 10/10 |
| Compressed dump | 8.9 MiB |
| Database import | 34.499 seconds |
| Import exit | 0 |
| History table rows | 415,924 |
| Templates | 235 |
| Dashboards | 58 |
| Database integrity exit | 0 |

The later exercise intentionally restored only the database. Do not start restored monitoring services merely to demonstrate this process. The original database dump, commands specific to live schema names and original recovery credentials are omitted.

## Recovery planning lessons

An authorized restoration should establish isolation before any restored application starts, select the intended backup and trusted expected hash, use compatible packages, validate data separately from service behavior, preserve the live environment, and record failures and omissions. Do not perform recovery by overwriting a running database or replaying private commands from a public portfolio.
