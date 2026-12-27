# KAN-22 · Staff wireframes and navigation

[KAN-36 · Staff sign-in, authorisation and audit](../access/README.md) covers W1–W5. After workspace selection, Counter Staff enter 01, Inventory Staff enter 06, managers enter 07 and administrators use the separate oversight view.

Screens 00–09 cover store work. Staff sign in before 00. Screen 01 collects match details and 02 shows a verified profile only. See the separate [administrator wireframe](../access/KAN-15-Access-Administration.png). [Decision record](../Decisions.md) · [Mermaid atlas](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/Mermaid-atlas)

[Editable draw.io document](KAN-22-HCI.drawio) · [Jira task](https://enterprisesystems-2026.atlassian.net/browse/KAN-22) · [KAN-21 review](../erd/README.md#kan-21-review)

**Draft for a desktop staff workstation.** Download the raw file, open it in draw.io and start at **00 Navigation**. Follow the linked shapes or use the numbered tabs. Screen actions illustrate example destinations. The right column describes alternative states for reviewers. It sits outside the proposed staff interface. The forms contain fictional examples and do not process data.

![Counter journey with independent inventory and report entry points](KAN-22-HCI-Navigation.png)

**Receipt timing.** Screen 05 shows the stock position at confirmation, including on a recovered receipt. A later inventory read can legitimately show another balance. The prompt to check inventory does not grant an inventory role. Use a permitted stock lookup or ask authorised staff.

## Screen guide

| Page | Story | Review focus |
| --- | --- | --- |
| [01 · Lookup](KAN-22-HCI-Lookup.png) | KAN-4 | Enter C001, the supplied name and date of birth at Store A. Clear any previous record on an unsuccessful search. |
| [02 · Customer](KAN-22-HCI-Customer.png) | KAN-4, KAN-5 | After a successful match, review earlier medicines, allergies and conditions. Stop if details differ. |
| [03 · Request](KAN-22-HCI-Request.png) | KAN-6, KAN-7 | Enter quantity and check usable stock. M101 prompts for DOB evidence. M102 skips this check. Record the decision without copying ID evidence. |
| [04 · Confirmation](KAN-22-HCI-Confirmation.png) | KAN-7, KAN-8 | Recheck the summary. Editing invalidates approval. Changing the customer or store starts a new request. Cancel only before commitment. |
| [05 · Receipt](KAN-22-HCI-Receipt.png) | KAN-8, KAN-9 | R101 returns receipt P101. One unit reduces usable stock from ten to nine. Show the warning immediately. |
| [06 · Inventory](KAN-22-HCI-Inventory.png) | KAN-6, KAN-9 | Separate workspace with the opening fixture. A0 is expired. A1 and A2 supply ten usable units. An authorised switch to B shows 24 and clears A's warning. |
| [07 · Reports](KAN-22-HCI-Reports.png) | KAN-10 | Independent report fixture for 15 January 2027. P01 and P02 give three units. Exclude refused P04 and next-day P03. |
| [08 · Recovery](KAN-22-HCI-Recovery.png) | KAN-8 | Check R101 after a lost reply. A saved result opens the original receipt. A confirmed failure allows revalidation. While unresolved, block a second confirmation. |
| [09 · Exceptions](KAN-22-HCI-Exceptions.png) | KAN-4 to KAN-10 | Compare error messages and next actions. No matching rows, denied access and a service failure require different responses. |

## Interaction decisions

**Revised screens 03, 05 and 07.** Failed or unavailable evidence now leads to the refusal example on 09 before staff clear the customer. A receipt stays in the counter workspace. An interrupted handover needs escalation, and the screen makes no claim that a handover status exists. The manager can choose from permitted stores before running the report.

For an unknown item, display “Choose a listed medicine”. For fractional, negative or zero units, display “Enter a positive whole number”. When the requested amount exceeds usable stock, show the available quantity for this item and store. Clear previous approval when an edit starts. On returning to 03 from 04, repeat the match using the 02 details panel with the action “Reconfirm customer” for the current revision. Only the initial match opens a request. A different customer requires a new request.

- **Prevent wrong-customer actions.** Keep store context visible. Match the customer before opening a request. Clear details on mismatch, failed lookup or session expiry. Inventory and reporting roles see only permitted information.
- **Make the commitment visible.** The ID decision leads to a separate review screen. This adds a step but gives staff one place to catch a wrong item or quantity. Only the API can authorise a save. Check the current request before retrying. Escalate an interrupted handover using the receipt. The team has yet to agree a correction process.
- **Design for keyboard use.** Start focus in the ID field. Move through labelled fields in reading order, then the action group. Put focus on the invalid field after rejection and on the new heading after navigation. Keep a visible focus outline. Skip disabled controls and show the reason beside them. Announce warnings and recovery results in text. Keyboard operation and announcements require testing in the eventual interface.

## Teammate walkthrough pending

Ask a teammate to follow the screens without coaching. Record the screen, expected action, observed action, hesitation or error, proposed change and decision on KAN-22. No participant results have been collected.

1. Find C001 and explain how to reject a same-name mismatch. Compare unreviewed allergies with a reviewed empty record.
2. Supply one M101 after a pass. Repeat with unavailable ID. Identify when stock changes and when handover is allowed.
3. Lose the reply on 04. Show how to find R101 without creating a second supply. Explain what to do if the receipt already exists.
4. Compare expired, missing and unavailable inventory. Then try an unauthorised store. Identify what must disappear from the screen.
5. Run the 15 January report. Filter to C001 and M102 for a valid empty result, then reverse the dates. Explain the difference and reset.

## Evidence

Assignment.docx images 7–8 describe the case, while images 12 and 18 request HCI wireframe mock-ups. The Bizagi lecture examples in images 3 and 12–13 inform role separation, labelled choices and exits through [KAN-16](../to-be/README.md). The navigation map describes screens rather than BPMN events. The desktop layout, sample names and control choices are proposals. Check the older extracts against the current brief.

[Assignment source register](../../01-project-management/COMP70047-Assignment-Guide.md#10-source-register) · [HCI requirements and fixtures](../../02-system-analysis/Business-Requirements-and-User-Stories.md#7-screen-behaviour-and-quality-requirements) · [API access boundaries](../architecture/README.md) · [Testing strategy](../../04-testing/Testing-Strategy.md)
