# KAN-87 · Local MySQL and Workbench

**27 December 2026 · Done** · [Jira task](https://enterprisesystems-2026.atlassian.net/browse/KAN-87) · [Database conventions](https://github.com/EnterpriseSystems-2026/prescription-management-docs/blob/main/03-system-design/contracts/Database-conventions.md)

The backend workstation now uses local MySQL. The student subscription was disabled. The [Southeast Asia assessment](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-87-Azure-Review) remains a conditional deployment option under KAN-93.

## Open the database on this Windows account

1. After restarting Windows, run **PMS MySQL - Start** from Start. The server runs on demand.
2. Launch **MySQL Workbench - PMS**. Open **PMS Local - pms_dev** once. Check for **Connected** and look for **pms_dev** under **Schemas**.
3. Reconnect and refresh Schemas after a permission change. KAN-45 and KAN-43 installed eight application tables. The runtime account cannot read EF migration history. **PMS MySQL - Open** provides command-line access.
4. Close sessions before running **PMS MySQL - Stop**. For connection failures check server startup, port ownership and CA location before changing client settings.

## Verified settings

| Check | Result |
|---|---|
| Software | [MySQL Community Server](https://dev.mysql.com/downloads/mysql/8.4.html) 8.4.13 and [MySQL Workbench](https://dev.mysql.com/downloads/workbench/) 26.10.0.1, Windows x64. Oracle signatures and published checksums verified. |
| Endpoint | Classic MySQL on 127.0.0.1 port 3306 only. X Protocol off. |
| Profile | Database and username both pms_dev. SSL required for this account. VERIFY_CA checks the local certificate chain without hostname validation. |
| Storage | InnoDB, utf8mb4, utf8mb4_0900_ai_ci, UTC (+00:00). |
| Grants | Table-level runtime grants only. See the matrix below. |
| Evidence | Workbench connected after reopening. Server metadata confirmed pms_dev and TLS 1.3. A setup probe inserted one row and rolled back to zero. The probe table was removed. Server restart passed. Initial setup ended with zero tables before KAN-45. |

## Reproduce safely

Install the signed tools and initialise a separate local data directory. Apply the loopback and storage settings above. Create an empty database. Apply the reviewed EF migration with the migration identity before granting the runtime account table access. Use unique credentials. Create a classic TCP profile with the local CA and save the restricted password in Windows Credential Manager. Verify grants, encryption and restart. The shortcuts above are specific to this workstation.

The public CA here is `%LOCALAPPDATA%\EnterpriseSystems-2026\MySQL84\data\ca.pem`. Keep the data directory, credentials, private keys and connection secrets out of Git and screenshots. Never expose the database to the LAN.

## Migration permissions and test isolation

**Passed on 27 December 2026.** Both identities require SSL and connect from loopback. The migration login negotiated TLS 1.3 with CA verification. Its Windows-encrypted credential is separate from the runtime credential and stored outside Git. Workbench remains on the restricted account.

## Current permissions after KAN-43

[Local migration evidence](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-45-Session-Persistence) · Both accounts require TLS on loopback. [KAN-43 local HTTPS checks](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-43-Backend-Sessions) cover four synthetic accounts and two stores.

| Identity | Scope | Granted privileges |
|---|---|---|
| pms_dev | staff_accounts, staff, stores, staff_assignments, organisation_grants | SELECT |
| pms_dev | staff_sessions | SELECT, INSERT, UPDATE, DELETE |
| pms_dev | session_assignments | SELECT, INSERT, DELETE |
| pms_dev | audit_events | INSERT only |
| pms_dev | EF history, schema changes and future tables | None |
| pms_migrate | pms_dev only | SELECT, INSERT, UPDATE, DELETE, CREATE, ALTER, INDEX and REFERENCES |

The migration grant escapes the underscore at schema level. Runtime has no schema-wide grant. Neither login has DROP or GRANT OPTION. ALTER can still remove columns, so keep the migration identity out of runtime settings. Review destructive migration requirements separately under KAN-89.

### Rehearsal evidence

1. A local administrator created two fresh databases with unique run names and ownership markers. Each test account had data access to its own probe table only. Migration access to A was temporary.
2. The migration login created and altered a table and added an index in A. Both test users inserted the same key with distinct values (11 and 22). Updates and deletes rolled back independently to those values.
3. Ten operations were denied with MySQL errors 1044 or 1142. Both test users failed to alter tables or enter pms_dev. The runtime login could read neither test table. Cross-database reads and writes failed. The migration login could not read B or enter A after revocation.
4. Cleanup checked the local server UUID, name format, exact names issued by the run and a random ownership token. The guard refused pms_dev, demo, shared, system and unrelated names and a mismatched token. Removing A preserved B at 22. Final inventory showed no temporary users, grants or test databases and zero tables in pms_dev.

### Repeat the check

Start local MySQL. Under the provisioning Windows account, run this local administration helper from PowerShell.

```powershell
powershell.exe -NoProfile -ExecutionPolicy RemoteSigned -File "$env:LOCALAPPDATA\EnterpriseSystems-2026\MySQL84\Test-PmsIsolation.ps1"
```

The helper uses the protected administrator credential for setup and cleanup. It takes no database name from the operator. Expect ten denials, a PASS line and the final inventory. If interrupted, inspect the run and ownership evidence before cleanup. Never delete by prefix alone.

## Follow-up tasks

- **KAN-84 and KAN-85** — Confirm the permitted stack and reproduce the development tools on a second machine.
- **KAN-89** verified provider compatibility on disposable databases. KAN-94 still owns automated fixture isolation.
