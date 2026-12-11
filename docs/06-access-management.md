# Access management

Access requests are where a service desk meets security. The aim is simple: everyone has the access their role needs, nobody keeps access they no longer need, and every change can be traced to a request.

## Principles

1. **Least privilege by default.** New access starts at the lowest level that lets the person do the job.
2. **The system owner approves**, not IT. IT grants and records; the owner of the data decides.
3. **Single sign-on where possible.** Systems connected to the identity provider (Google Workspace, Okta or similar) get access through groups, so removing a person from the identity provider removes access everywhere at once.
4. **MFA everywhere it is available**, enforced at the identity provider.
5. **Every change has a request.** If access was granted without one, create the request afterwards and link it.

## Joiner, mover, leaver

| Event | Request type | Who triggers it | Key steps |
|---|---|---|---|
| **Joiner** | New starter | Manager or HR, at least 5 business days before the start date | Account in the identity provider · groups from the role template · licences · device prepared and enrolled in MDM · welcome instructions |
| **Mover** | Role change | Manager, before the effective date | Add access for the new role · **remove access the old role needed** · update groups and licences |
| **Leaver** | Leaver | Manager or HR, as soon as the last day is known | Checklist created automatically ([rule 06](../automation/rules/06-leaver-checklist.yaml)), see [template](../templates/offboarding-checklist.md) |

Movers are the case most often missed: people collect access with every role change. The role change request type therefore asks explicitly what to **remove**.

## Role templates

A role template is a named bundle of groups and licences for a job family (for example "Customer support", "Engineering", "Finance"). New starter and Role change requests pick a template, and the access steps follow from it. Keep templates in one place the whole team can read, and review them with team leads twice a year.

## Time-bound and elevated access

- Access requested "until a date" gets a due date and an internal reminder to remove it.
- Admin rights are granted to named people, never to shared accounts, and are reviewed in the quarterly access review.

## Quarterly access review

For each critical system (identity provider admins, finance tools, production data, the JSM site itself):

1. Export the current list of users and roles.
2. Send it to the system owner with a deadline.
3. The owner marks each person: keep, reduce, remove.
4. IT applies the changes through requests, so the review leaves a trail.

Use the [access request template](../templates/access-request.md) for the information each request should carry.
