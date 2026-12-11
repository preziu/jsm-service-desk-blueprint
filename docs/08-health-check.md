# Health check

A JSM site drifts: request types nobody uses, automation rules that fail quietly, admins who changed roles a year ago. A short recurring check keeps it clean.

## Monthly (30 minutes)

- [ ] **Automation audit log:** no rules with repeated errors; each failure has an explanation.
- [ ] **Automation usage** against the plan's limit; rules using most executions are still needed.
- [ ] **Stale requests:** `project = IT AND resolution = EMPTY AND updated <= -30d` is empty or every item has a reason.
- [ ] **Unassigned requests** older than one business day: none.
- [ ] **SLA goals** still match the priorities and request types in use.
- [ ] **Queues:** each queue is still used in the daily review; empty ones are removed.
- [ ] **Satisfaction comments** read and, where needed, followed up.

## Quarterly (2 hours)

- [ ] **Request types:** usage per type over the quarter; merge or remove types with almost no traffic.
- [ ] **Fields:** unused custom fields removed; help text still accurate.
- [ ] **Knowledge base:** articles older than six months reviewed; repeated "Ask IT a question" topics turned into articles.
- [ ] **Agent licences:** every licensed agent worked on requests this quarter.
- [ ] **Customer access:** who can raise requests (everyone in the organisation, not the whole internet).
- [ ] **Admin roles:** site and product admins are named people who still need the role.
- [ ] **API tokens and integrations:** each integration (Slack intake, workflow tools, scripts) has an owner and still works.
- [ ] **Approvals:** approver lists and system owners match the current organisation.
- [ ] **Role templates** reviewed with team leads (twice a year).

Record each check as a request in the IT project, with findings in the description and follow-up work linked to it. The history of health checks then lives next to the work it produced.
