# KAN-89 · EF Core 10 with local MySQL 8.4

**27 December 2026 · Standalone provider test** · [KAN-89](https://enterprisesystems-2026.atlassian.net/browse/KAN-89) · [Local MySQL setup](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-87-Local-MySQL)

The following combination passed on the backend workstation against MySQL Community Server 8.4.13. This exercise used a disposable .NET console project outside the source repositories. KAN-86 remains open. The application still needs its own package pins, lock file, tool manifest, configuration and integration checks before KAN-45.

## Tested versions

| Component | Exact version |
|---|---|
| .NET SDK / target | 10.0.405 / net10.0 |
| Microsoft.EntityFrameworkCore, Relational and Design | 10.0.16 each |
| Local dotnet-ef | 10.0.16 via tool manifest. Global 10.0.2 unchanged. |
| [MySql.EntityFrameworkCore](https://www.nuget.org/packages/MySql.EntityFrameworkCore/10.0.12) | 10.0.12 |
| [MySql.Data](https://www.nuget.org/packages/MySql.Data/26.10.0) | 26.10.0 |

The resolved provider dependencies list minimum EF Core and Relational 10.0.12 and MySql.Data 26.10.0. Exact direct references, the NuGet lock file and a locked restore confirmed the versions above. The build reported zero warnings and errors.

## Test procedure and results

1. Start two independent runs in sequence on loopback. For each, generate a unique empty database, a migration login and a data-only login. Require TLS and verify the local CA. Never pass the development or administrator credentials to EF.
2. Review the forward and reverse scripts. InitialProbe creates a synthetic InnoDB table with an integer key and a required 40-character label. IndexProbe adds a unique label index. Each change writes one EF history entry. The reverse script drops the index, then the probe table, and removes the corresponding history entries. No clinical entities were used.
3. Apply from empty. Both runs produced two history records at version 10.0.16 and one unique label index. Applying again reported no migrations to run. This proves repeat application through EF history tracking. Raw SQL replay was not tested.
4. Use the runtime account to commit row 1, write row 2 in another transaction and roll back. The readback returned only row 1. An independent server query agreed. MySQL rejected runtime ALTER on both targets with error 1142.
5. On A, revert the index migration and check that the committed row survives. Grant DROP on the disposable probe table only for the reverse migration to zero. Check that the table is gone and the history has no rows. Revoke DROP, reapply both changes and confirm an empty probe table. Repeat from a fresh database B. Neither permanent development account received extra permissions.
6. Before cleanup check the local server UUID, the exact generated name and a per-run token on the temporary migration account. Remove only that database and its temporary users. The final inventory showed zero tables in pms_dev and no test databases or users.

## Findings for implementation

- **TLS.** The default connector negotiated TLS 1.2 with VerifyCA. Explicitly setting tls-version to TLSv1.3 succeeded in the final run. Use the verified local CA. A hosted server requires its own hostname and certificate checks.
- **Model consistency.** A test edit temporarily omitted the unique index. The EF pending-model check caught the discrepancy. The diagnostic migration was removed without applying it. Restoring the index made the final check pass. Repeat the model check after building the actual API.
- **Recovery.** Transaction rollback covered data writes. Schema recovery used explicit reverse migrations on a disposable target. Preserve the normal no-DROP policy. Require a separate review before any destructive change. No backup restore or hosted recovery is claimed.
- **Ownership.** Keep the synthetic model, SQL and migration history outside the API. The first application migration belongs to the API repository after KAN-86. KAN-94 owns the later fixture lifecycle.

## Repeating the local check

The workstation-only lab is in `%LOCALAPPDATA%\EnterpriseSystems-2026\MySQL84\KAN89-df1ba5477f`. Start the local server first. Review the lab before running `Repeat.ps1` in a fresh PowerShell 7 process. It uses local administrative access to create and clean up random targets. Keep the lab private. The two successful runs print PASS a and PASS b. On interruption check exact ownership before cleanup. Never delete by prefix.

For independent reproduction on another machine, recreate the pinned sandbox with a local tool manifest, the synthetic model above and two empty isolated targets. Use separate, TLS-required migration and runtime logins following [KAN-87](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-87-Local-MySQL). Compare history counts, index uniqueness, committed IDs and final cleanup. The lab files are intentionally outside the product repositories.
