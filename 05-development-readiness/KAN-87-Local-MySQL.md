# KAN-87 · Local MySQL and Workbench

**27 December 2026 · In Progress** · [Jira task](https://enterprisesystems-2026.atlassian.net/browse/KAN-87) · [Database conventions](https://github.com/EnterpriseSystems-2026/prescription-management-docs/blob/main/03-system-design/contracts/Database-conventions.md)

The backend workstation now uses local MySQL. The student subscription was disabled. The [Southeast Asia assessment](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-87-Azure-Review) remains a conditional deployment option under KAN-93.

## Open the database on this Windows account

1. After restarting Windows, run **PMS MySQL - Start** from Start. The server runs on demand.
2. Launch **MySQL Workbench - PMS**. Open **PMS Local - pms_dev** once. Check for **Connected** and look for **pms_dev** under **Schemas**.
3. The database is empty by design. Leave application tables to future API-owned EF Core migrations. **PMS MySQL - Open** provides command-line access.
4. Close sessions before running **PMS MySQL - Stop**. For connection failures check server startup, port ownership and CA location before changing client settings.

## Verified settings

| Check | Result |
|---|---|
| Software | [MySQL Community Server](https://dev.mysql.com/downloads/mysql/8.4.html) 8.4.13 and [MySQL Workbench](https://dev.mysql.com/downloads/workbench/) 26.10.0.1, Windows x64. Oracle signatures and published checksums verified. |
| Endpoint | Classic MySQL on 127.0.0.1 port 3306 only. X Protocol off. |
| Profile | Database and username both pms_dev. SSL required for this account. VERIFY_CA checks the local certificate chain without hostname validation. |
| Storage | InnoDB, utf8mb4, utf8mb4_0900_ai_ci, UTC (+00:00). |
| Grants | SELECT, INSERT, UPDATE and DELETE on pms_dev only. No schema administration. |
| Evidence | Workbench connected after reopening. Server metadata confirmed pms_dev and TLS 1.3. A setup probe inserted one row and rolled back to zero. The probe table was removed. Server restart passed. Final table count was zero. |

## Reproduce safely

Install the signed tools and initialise a separate local data directory. Apply the loopback and storage settings above. Create an empty database and a restricted local user with the listed grants. Use unique credentials. Create a classic TCP profile with the local CA and save the restricted password in Windows Credential Manager. Verify grants, encryption and restart. The shortcuts above are specific to this workstation.

The public CA here is `%LOCALAPPDATA%\EnterpriseSystems-2026\MySQL84\data\ca.pem`. Keep the data directory, credentials, private keys and connection secrets out of Git and screenshots. Never expose the database to the LAN.

## Remaining checks

- **KAN-87** — Verify a separate migration identity and a disposable local test database. Confirm exact target and ownership before cleanup. Never reset pms_dev or shared or assessed databases.
- **KAN-84 and KAN-85** — Confirm the permitted stack with the lecturer and reproduce the environment on another machine.
- **KAN-89** — Later prove provider compatibility, migrations and rollback with synthetic data. No application code or migrations were created here.
