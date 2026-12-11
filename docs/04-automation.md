# Automation

Automation in this blueprint does the routine steps around a request, so the team spends its time on the request itself. Each rule is described as a readable spec in [automation/rules/](../automation/rules/): trigger, conditions, actions and the reason it exists.

| # | Rule | Trigger | What it removes |
|---|---|---|---|
| 01 | [Route new requests](../automation/rules/01-route-new-requests.yaml) | Work item created | Manual assignment of predictable work |
| 02 | [Set priority from impact and urgency](../automation/rules/02-set-priority-from-impact-urgency.yaml) | Work item created | Guessing priority; arguing about it later |
| 03 | [Warn before an SLA breach](../automation/rules/03-sla-breach-warning.yaml) | SLA threshold | Breaches nobody noticed until the monthly report |
| 04 | [Auto-close silent requests](../automation/rules/04-auto-close-waiting-for-customer.yaml) | Scheduled, daily | Chasing employees who already solved the problem |
| 05 | [Reopen on customer reply](../automation/rules/05-reopen-on-customer-reply.yaml) | Work item commented | Replies lost in a "Waiting" status |
| 06 | [Leaver checklist](../automation/rules/06-leaver-checklist.yaml) | Work item created | Forgotten offboarding steps |
| 07 | [Remind approvers](../automation/rules/07-remind-approvers.yaml) | Scheduled, daily | Requests stuck waiting for a manager |

## Conventions

- **One rule, one job.** Small rules are easier to read in the audit log and easier to switch off when something misbehaves.
- **Rule actor.** Rules run as the automation actor. Comments meant for employees are added as public comments; anything else is internal.
- **Names start with a number** that matches the spec file, so the rule list in JSM and this repository stay in step.
- **Every rule has an owner** in its description. The owner checks its audit log in the monthly [health check](08-health-check.md).
- **Automation usage counts against the plan's limits.** Scheduled rules use JQL to process only the work items that need action, instead of running for every work item.

## Smart values used in the specs

| Smart value | Meaning |
|---|---|
| `{{issue.key}}` | Work item key, e.g. IT-123 |
| `{{issue.summary}}` | Summary |
| `{{issue.url}}` | Link to the work item |
| `{{issue.reporter.displayName}}` | Name of the person who raised the request |
| `{{issue.priority.name}}` | Priority |
| `{{comment.internal}}` | `true` for an internal note, `false` for a reply to the customer |
| `{{initiator.accountId}}` | Account that triggered the rule |
