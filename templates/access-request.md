# Access request: what each request should record

Use this as the field list for the "Request access to a system" request type, and as a checklist when access is granted.

## From the requester

| Field | Example | Why |
|---|---|---|
| System | Finance reporting tool | Routes the approval to the right owner |
| Access level | Read-only | Least privilege starts here |
| Business reason | Preparing the monthly cost report | Lets the owner judge the request |
| Until when (optional) | 31.03 | Time-bound access gets a removal reminder |

## Approval trail

| Step | Who | Recorded as |
|---|---|---|
| 1 | Requester's manager | JSM approval |
| 2 | System owner | JSM approval |
| 3 | IT grants access | Internal note: group or role added, date |
| 4 | Requester confirms access works | Customer reply or auto-close |

## When granting

- [ ] Access given through a group in the identity provider where possible, not to the individual account.
- [ ] Access level matches what was approved, not more.
- [ ] If time-bound: due date set and removal reminder created.
- [ ] Internal note added with what exactly was changed.
