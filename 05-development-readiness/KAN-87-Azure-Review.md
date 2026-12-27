# KAN-87 · Azure MySQL readiness review

**27 December 2026 · Provisioning blocked** · [KAN-87](https://enterprisesystems-2026.atlassian.net/browse/KAN-87) · [Workstation checks](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-85-Setup)

The backend lead can continue independent workstation checks. Hold database creation, migrations and integration tests. The project still requires Azure MySQL only. No local database, paid upgrade or alternative hosting has been approved.

## What the portal showed

| Read-only check | Evidence | Consequence |
|---|---|---|
| Subscriptions and Education overview | Azure for Students was disabled and its free credit was exhausted. The displayed benefit expiry falls after the coursework deadline of 10 February 2027. | The existing benefit cannot fund this work. Expiry is separate from remaining credit. |
| Quotas → Azure Database for MySQL flexible servers | Subscription and region selectors were disabled, both showing 0 of 0. | No quota figure was available. Do not infer zero vCores or assume capacity from a VM quota. |
| Product and region | Microsoft lists [MySQL 8.4 as generally available](https://learn.microsoft.com/en-us/azure/mysql/concepts-version-policy) and [Southeast Asia as supported](https://learn.microsoft.com/en-us/azure/mysql/overview). | Southeast Asia is the preferred region. Subscription policy, regional capacity, exact patch and availability of the proposed size with 8.4 remain unverified. |
| Connectivity | No project server or approved endpoint was available for this review. | DNS, outbound TCP 3306, authenticated TLS, permissions and recovery remain untested. The workstation HTTPS certificate does not establish database trust. |

## Student allowance and Southeast Asia setup

**Target cost is USD 0 for the covered database meters only.** [Azure for Students](https://azure.microsoft.com/en-us/free/students) lists a 12-month MySQL Flexible Server benefit for eligible subscriptions. Check the remaining offer period and usage on the actual subscription. Creating a server does not restart the benefit.

| Monthly allowance | Proposed development use |
|---|---|
| 750 Burstable B1ms hours | One Standard_B1ms server. A 31-day month uses 744 hours, leaving only six hours if no other instance uses the allowance. |
| 32 GB database storage | Select 20 GiB if offered. Check the billed quantity and monitor growth. |
| 32 GB backup storage | Use seven days of locally redundant backups. Monitor actual backup volume separately. |

### Azure portal steps

1. Open [Azure portal](https://portal.azure.com/) → **Subscriptions**. Select an authorised **Active** Azure for Students subscription. If disabled, stop. If a teammate owns an eligible subscription, have them verify the offer and use named access for approved team work. Never share sign-in details.
2. In **Education → Overview**, check the offer dates. In **Subscriptions → Overview → Top free services by usage → View all free services**, where available, check the MySQL Flexible Server compute, storage and backup meters and remaining quantities. If missing or unclear, confirm eligibility with Azure support before relying on zero cost. An active account or a credit balance alone is insufficient.
3. In **Quotas → Azure Database for MySQL flexible servers**, select the subscription and **Southeast Asia**. Verify remaining capacity and permitted regions. Confirm the project prerequisites below before creating any resource group or server.
4. After approval, search for **Azure Database for MySQL flexible servers** and open **Create**. Select an approved project resource group, a unique server name, **Southeast Asia**, **MySQL 8.4** and **Development**. Stop if any required option is unavailable.
5. Open **Compute + storage**. Select **Burstable → Standard_B1ms** and the settings above. Keep high availability, geo-redundant backups and paid add-ons off. Check storage autogrowth and additional IOPS before proceeding. Keep the administrator credential in approved secret storage.
6. On **Networking**, use the restricted connection plan below. Under **Review + create**, verify the exact subscription, region, engine, size, backups and network rules. A retail estimate or successful validation cannot confirm free eligibility. Stop before the final **Create** unless both the offer and provisioning approval are confirmed.
7. After authorised creation, verify TLS and permissions below. Recheck [free usage](https://learn.microsoft.com/en-us/azure/cost-management-billing/manage/check-free-service-usage) and **Cost Management → Cost analysis** after usage posts and weekly thereafter. Review unexpected charges immediately. Budget alerts do not cap spending.

[Microsoft portal walkthrough](https://learn.microsoft.com/en-us/azure/mysql/flexible-server/how-to-deploy-on-azure-free-account) · [Student renewal and credit rules](https://learn.microsoft.com/en-us/azure/education-hub/faq)

### Retail comparison if the allowance does not apply

[Azure retail meters for Southeast Asia](https://prices.azure.com/api/retail/prices?$filter=armRegionName%20eq%20%27southeastasia%27%20and%20serviceName%20eq%20%27Azure%20Database%20for%20MySQL%27%20and%20priceType%20eq%20%27Consumption%27) on 27 December 2026 give **USD 21.74** for 730 hours at USD 0.026 plus 20 storage units at USD 0.138 per month. This excludes excess backups, IOPS, networking, logs, application hosting and taxes. This scenario is unapproved. If the offer is unavailable, pause and review funding.

## How to unblock the work

1. **Project lead and subscription owner** — Check the exhausted balance in Cost Management. If unexpected, ask Azure support to reconcile usage. Request an active university subscription or approved teaching credits before relying on renewal. [Student offer terms](https://learn.microsoft.com/en-us/azure/education-hub/faq) distinguish early exhaustion from annual renewal. Resolve KAN-84 with the lecturer and complete the KAN-85 second-machine check.
2. **Backend lead** — On an approved active subscription check allowed locations, Microsoft.DBforMySQL provider status, access rights and MySQL regional usage against the limit. Confirm capacity for at least one B1ms, version 8.4 and 20 GiB together. Record the date, region, used and available capacity, and any policy restrictions. If the quota is hidden, seek confirmation from the subscription administrator.
3. **Project lead** — Agree a spending ceiling, named cost owner and removal date before creation. Review costs weekly and immediately after the demonstration. Retain sanitised assessment evidence before authorised cleanup and verify that billing stops. Recheck the full deployment budget under KAN-93.

## Secure connection checks after separate approval

- Prefer private routing with working DNS if already available. Otherwise require approval for [public access](https://learn.microsoft.com/en-us/azure/mysql/flexible-server/concepts-networking-public) limited to the backend workstation’s current outbound IP. Never allow all Azure services or all internet addresses. Remove temporary exceptions after use.
- Connect from the API host to the assigned server DNS name over TCP 3306. Require [TLS with CA and hostname verification](https://learn.microsoft.com/en-us/azure/mysql/flexible-server/security-tls-how-to-connect). Verify the session cipher, confirm invalid server identity fails and check that an unapproved source cannot connect.
- Keep credentials outside Git and browser code. Separate administration, migration and runtime grants. Confirm permitted reads and denied schema changes under the runtime identity. Capture only pass/fail evidence without secrets, hostnames or IPs.
- Record server patch, InnoDB, character set, collation and time zone. Use an isolated disposable database with synthetic data for KAN-89. Test rollback and recovery before sharing results. Never reset a shared or demonstration target.

KAN-87 stays open until the approved environment passes these checks. No account, network, quota or resource changes were made during this review.
