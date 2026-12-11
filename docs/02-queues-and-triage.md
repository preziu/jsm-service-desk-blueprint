# Queues and triage

Queues are saved JQL filters. A small team needs few of them, ordered so that the most urgent work is always at the top.

## Queues

Project key `IT` is used in all examples.

| # | Queue | JQL | Purpose |
|---|---|---|---|
| 1 | Major incidents | `project = IT AND resolution = EMPTY AND priority = Highest` | Anything stopping many people. Checked continuously. |
| 2 | SLA at risk | `project = IT AND resolution = EMPTY AND ("Time to first response" < remaining("1h") OR "Time to resolution" < remaining("4h"))` | Requests about to breach. |
| 3 | Unassigned | `project = IT AND resolution = EMPTY AND assignee IS EMPTY ORDER BY priority DESC, created ASC` | New work waiting for triage. |
| 4 | Waiting for approval | `project = IT AND status = "Waiting for approval"` | Chase approvers that block work. |
| 5 | Waiting for customer | `project = IT AND status = "Waiting for customer" ORDER BY updated ASC` | Requests auto-closed after 5 days without a reply. |
| 6 | People changes this week | `project = IT AND resolution = EMPTY AND "Request Type" IN ("New starter", "Role change", "Leaver") ORDER BY duedate ASC` | Starters and leavers have hard dates. |
| 7 | All open | `project = IT AND resolution = EMPTY ORDER BY priority DESC, created ASC` | Everything else. |

Adjust the request type names in queue 6 to the names on your site.

## Priority matrix

Priority is set from two answers on the "Report a problem" form, not chosen freely.

| Impact \ Urgency | Can't work at all | Can work with a workaround | Not blocking |
|---|---|---|---|
| **Whole company or a key system** | Highest | High | Medium |
| **A team** | High | Medium | Low |
| **One person** | Medium | Low | Low |

An automation rule sets the priority on creation (see [rule 02](../automation/rules/02-set-priority-from-impact-urgency.yaml)). The team can still change it during triage, and the change is visible in the history.

## Daily queue review

Fifteen minutes at the start of the day, the whole team, the same order every time:

1. **Major incidents.** Is anything ongoing? Who leads, when is the next update?
2. **SLA at risk.** Unblock or re-prioritise each item.
3. **Unassigned.** Assign everything; nothing stays unassigned after the review.
4. **Waiting for approval.** Chase approvers for anything older than one business day.
5. **People changes this week.** Confirm starters' equipment and accounts, and leavers' offboarding dates.
6. **Capacity.** Who is out, who is on project work, who takes urgent requests today.

The review is how the team covers for each other: everyone sees the whole queue, not only their own requests.

## Handling a major incident

- One person leads and communicates; others fix.
- First update to affected people within 30 minutes, then at fixed intervals, even if the update is "still investigating".
- After resolution: a short post-incident note within two business days (what happened, impact, root cause, what changes). Use [the incident comms template](../templates/major-incident-update.md).
