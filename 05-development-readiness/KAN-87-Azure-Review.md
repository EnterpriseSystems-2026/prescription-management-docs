# KAN-87 · Azure MySQL readiness review

**27 December 2026 · Provisioning blocked** · [KAN-87](https://enterprisesystems-2026.atlassian.net/browse/KAN-87) · [Workstation checks](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-85-Setup)

The backend lead can continue independent workstation checks. Hold database creation, migrations and integration tests. The project still requires Azure MySQL only. No local database, paid upgrade or alternative hosting has been approved.

## What the portal showed

| Read-only check | Evidence | Consequence |
|---|---|---|
| Subscriptions and Education overview | Azure for Students was disabled and its free credit was exhausted. The displayed benefit expiry falls after the coursework deadline of 10 February 2027. | The existing benefit cannot fund this work. Expiry is separate from remaining credit. |
| Quotas → Azure Database for MySQL flexible servers | Subscription and region selectors were disabled, both showing 0 of 0. | No quota figure was available. Do not infer zero vCores or assume capacity from a VM quota. |
| Product and region | Microsoft lists [MySQL 8.4 as generally available](https://learn.microsoft.com/en-us/azure/mysql/concepts-version-policy) and [UK South as supported](https://learn.microsoft.com/en-us/azure/mysql/overview). | UK South is a pricing example. Subscription policy, regional capacity, exact patch and availability of the proposed size with 8.4 remain unverified. |
| Connectivity | No project server or approved endpoint was available for this review. | DNS, outbound TCP 3306, authenticated TLS, permissions and recovery remain untested. The workstation HTTPS certificate does not establish database trust. |

## Indicative cost for one development server

[Azure retail meters for UK South](https://prices.azure.com/api/retail/prices?$filter=armRegionName%20eq%20%27uksouth%27%20and%20serviceName%20eq%20%27Azure%20Database%20for%20MySQL%27%20and%20priceType%20eq%20%27Consumption%27) in USD, checked 27 December. Assume one Burstable B1ms server, [20 GiB provisioned](https://learn.microsoft.com/en-us/azure/mysql/flexible-server/concepts-compute-storage), no high availability, seven days of locally redundant backups and no excess backup usage. No free allowance or discount assumed.

| Meter | Calculation | Monthly USD |
|---|---|---:|
| B1MS | 730 running hours × 0.019 | 13.87 |
| Storage Data Stored | 20 × 0.133 per GB-month | 2.66 |
| Base estimate | Compute plus storage | **16.53** |

At 100 running hours with the same full month of storage, the base would be **USD 4.56**. Stopping compute leaves storage costs. Excess LRS backup storage costs USD 0.10 per GB-month. Additional IOPS, logs, network traffic, private connectivity, separate servers, App Service and taxes are outside this estimate. Reprice before approval using [Azure pricing](https://azure.microsoft.com/en-us/pricing/details/mysql/flexible-server/). No spend was authorised.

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
