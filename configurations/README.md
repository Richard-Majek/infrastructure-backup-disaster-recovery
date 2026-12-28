# Sanitized configuration references

[Back to project](../README.md)

| Component | Recorded functional design |
|---|---|
| Linux backup job | Root-run protected configuration collector; database dump under separate restricted identity |
| Timer | Persistent calendar schedule on odd dates (not a strict 48-hour interval) |
| Post-run | Verify and export before retention |
| GPG | Encryption public key on source; recovery private key held separately |
| Checksum manifest | Ten internal file entries; independent encrypted archive checksum |
| Windows task | Interactive limited account; daily schedule; verified on-demand |
| SFTP | Dedicated key and strict verified host identity; read-only session |
| Retention | 3 recent, 2 weekly, 1 monthly, 3 exports; 3 Windows copies |
| Recovery VM | Restricted network, separate database, monitoring services masked for database-only test |

The original Bash/PowerShell scripts and full server configurations are private and were not exported for this case study. These descriptions are not a deployable backup or recovery recipe. No GPG material, keys, database grants, addresses or real accounts are included.
