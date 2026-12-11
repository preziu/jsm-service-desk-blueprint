# Offboarding checklist

Created automatically as sub-tasks by [rule 06](../automation/rules/06-leaver-checklist.yaml) when a Leaver request is raised. Due date: the last working day.

## Before the last day

- [ ] Last working day and handover person confirmed with the manager.
- [ ] List of systems and licences the person uses pulled from the identity provider and SaaS admin panels.
- [ ] Shared files and documents owned by the person identified for transfer.
- [ ] Device return method agreed (office drop-off or courier).

## At the end of the last working day

- [ ] Account suspended in the identity provider (this also ends SSO access to connected apps).
- [ ] Active sessions revoked; MFA devices and app passwords removed.
- [ ] Removed from groups, shared drives and Slack channels; Slack account deactivated.
- [ ] Email forwarding or auto-reply set, as agreed with the manager.

## After the last day

- [ ] Files, mailbox and calendar ownership transferred to the handover person.
- [ ] SaaS licences reclaimed and recorded.
- [ ] Devices received, checked and recorded in the asset inventory.
- [ ] Devices not returned on time: locked through MDM; wiped after the agreed period.
- [ ] Account deleted or archived according to the retention policy.
- [ ] Manager informed that offboarding is complete; request resolved.
