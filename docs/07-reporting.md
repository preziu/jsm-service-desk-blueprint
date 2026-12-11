# Reporting

A monthly service review needs a handful of numbers that lead to decisions. Everything below can be built from JSM reports or exported with [`scripts/sla_report.py`](../scripts/sla_report.py).

## KPIs

| KPI | Definition | Why it matters |
|---|---|---|
| Request volume | Requests created in the month, by request type and channel | Shows where demand comes from and whether the front door is used |
| Time to first response | Median and 90th percentile, business hours | What employees feel first |
| Time to resolution | Median and 90th percentile, business hours | Overall speed; the 90th percentile shows the long tail |
| SLA compliance | Met ÷ (met + breached), per metric and priority | Whether goals are realistic and kept |
| Reopen rate | Resolved requests reopened by the customer ÷ resolved requests | Quality of fixes |
| Backlog age | Open requests older than 14 days | Work that quietly stalls |
| Satisfaction | Average JSM satisfaction rating and response rate | The employee's view, with a sample size |
| Recurring problems | Top 5 categories of incidents | Candidates for a permanent fix |

Report percentiles alongside averages: one request open for three weeks can hide a month of fast work in an average.

## Monthly service review

Thirty minutes, the IT team plus whoever owns the service on the business side. Agenda in [templates/monthly-service-review.md](../templates/monthly-service-review.md):

1. Numbers against last month (5 min).
2. SLA breaches: causes, not individual blame (5 min).
3. Recurring problems: pick one to fix for good (10 min).
4. Catalog, queue or automation changes to make (5 min).
5. Decisions and owners (5 min).

## Getting the numbers

```bash
cd scripts
python sla_report.py \
  --jql 'project = IT AND resolved >= startOfMonth(-1) AND resolved < startOfMonth()' \
  --csv sla-last-month.csv
```

The script prints SLA compliance per metric and per priority, and writes one CSV row per request and SLA metric for further analysis.
