# SLA design

Two SLA metrics are enough for an internal desk: how quickly someone responds, and how quickly the issue is solved. Both are measured in business hours.

## Calendar

| Setting | Value |
|---|---|
| Name | Business hours |
| Time zone | Europe/Warsaw (use the team's time zone) |
| Working hours | Monday–Friday, 09:00–17:00 |
| Holidays | Public holidays of the team's country, added once a year |

If the team covers several time zones, create one calendar per support window and pick the calendar in the goal, not in the metric.

## Metric 1: Time to first response

The clock measures how long an employee waits before a person on the team replies.

| Condition | Setting |
|---|---|
| Start | Work item created |
| Pause | none |
| Stop | Comment: for customers · Entered status: Waiting for customer · Resolution: set |

An automatic acknowledgement email does **not** stop this clock. Only a reply from the team does.

## Metric 2: Time to resolution

| Condition | Setting |
|---|---|
| Start | Work item created |
| Pause | Status: Waiting for customer · Status: Waiting for approval |
| Stop | Resolution: set |

Pausing while waiting for the customer or an approver keeps the metric fair to the team. The [SLA report](../scripts/sla_report.py) also shows the total calendar time from creation to resolution, so long waits outside the team stay visible.

## Goals

| Priority (JQL) | Time to first response | Time to resolution |
|---|---|---|
| `priority = Highest` | 30 min | 4 h |
| `priority = High` | 2 h | 8 h (1 business day) |
| `priority = Medium` | 4 h | 24 h (3 business days) |
| `priority = Low` | 8 h (1 business day) | 40 h (5 business days) |
| All remaining work items | 8 h | 40 h |

Start with goals the team can meet 90% of the time today. Tighten them after two or three months of data, not before.

## Requests with a fixed date

New starter, Role change and Leaver requests have a due date set from the form (start date, effective date, last working day). They are tracked against the due date in the "People changes this week" queue rather than against a resolution SLA, because finishing a leaver's offboarding early is not the goal.

## JQL for SLA-based queues and reports

JSM adds functions for SLA fields:

```text
"Time to resolution" = breached()                # already breached
"Time to resolution" < remaining("4h")           # will breach within 4 business hours
"Time to first response" = running()             # clock is running
"Time to resolution" = paused()                  # clock is paused
"Time to resolution" = everBreached()            # breached at any point, including completed cycles
```
