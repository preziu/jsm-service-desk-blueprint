# Service catalog

The service catalog is what employees see on the help center. It decides how much back-and-forth the team needs before it can start work, so it is worth designing first.

## Portal groups

Group request types by what the employee wants to achieve, in their words, not by the IT team's internal structure.

| Portal group | Request types |
|---|---|
| **Something is broken** | Report a problem |
| **Access** | Request access to a system · Change or remove access |
| **People changes** | New starter · Role change · Leaver |
| **Hardware** | Request equipment · Return or replace equipment |
| **Software and SaaS** | Request software or a licence |
| **Questions** | Ask IT a question |

Eleven request types are enough for most internal desks of this size. More types usually mean more misfiled requests, not better routing.

## Request types and fields

Each request type collects only what the team needs to act without asking a follow-up question.

| Request type | Work type | Fields (beyond summary) | Approval |
|---|---|---|---|
| Report a problem | Incident | What is affected (select) · How many people are affected (select) · Can you keep working? (select) · Description · Screenshot | No |
| Request access to a system | Service request | System (select) · Access level (select) · Business reason · Until when (date, optional) | Manager, then system owner |
| Change or remove access | Service request | System · Change needed · Reason | System owner |
| New starter | Service request | Name · Start date · Team · Manager · Role template (select) · Equipment needed | Manager |
| Role change | Service request | Employee · Effective date · New team / role · Access to add · Access to remove | Manager |
| Leaver | Service request | Employee · Last working day · Equipment return method · Data handover to | Manager |
| Request equipment | Service request | Item (select) · Reason · Delivery address | Manager above a cost threshold |
| Return or replace equipment | Service request | Item · Asset tag · Reason (fault / upgrade / leaving) | No |
| Request software or a licence | Service request | Software · Number of seats · Business reason · Cost centre | Manager, then budget owner for paid tools |
| Ask IT a question | Service request | Description | No |

## Rules of thumb

- **Use selects instead of free text** wherever the answer drives routing or priority. "How many people are affected" with three options is more useful than a paragraph.
- **The "Report a problem" fields feed the priority matrix** in [02-queues-and-triage.md](02-queues-and-triage.md): affected scope gives impact, "Can you keep working?" gives urgency.
- **People changes are three separate request types**, because they trigger different checklists and different owners. See [06-access-management.md](06-access-management.md).
- **Help text under each field** should say why the information is needed. Employees fill in fields they understand.
- **Review the catalog quarterly** (see [08-health-check.md](08-health-check.md)): request types with almost no traffic get merged or removed; "Ask IT a question" requests that keep repeating become a new request type or a knowledge base article.
