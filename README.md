# JSM Service Desk Blueprint

![tests](https://github.com/preziu/jsm-service-desk-blueprint/actions/workflows/tests.yml/badge.svg)

A practical blueprint for running an **internal IT service desk on Jira Service Management (Cloud)** in a company of roughly 100–300 people, with a small IT team.

It covers the parts that decide whether a service desk actually works day to day: what people can ask for, how requests reach the team, how the queue is triaged, which SLAs make sense, which automations remove manual work, and how the service is reviewed and kept healthy.

Everything here is written from scratch and generic. It contains no configuration, data or documents from any employer.

## How a request flows

```mermaid
flowchart LR
    A[Employee] -->|Portal form| B(JSM request)
    A -->|Slack message| S[Slack intake] --> B
    A -->|Email| B
    B --> T{Triage<br/>daily queue review}
    T -->|Needs approval| P[Approval<br/>manager / system owner]
    P --> F
    T -->|Standard request| F[Fulfilment]
    T -->|Incident| I[Incident handling<br/>priority from impact x urgency]
    I --> F
    F --> R[Resolved<br/>customer notified]
    R -->|No reply in 5 days| C[Closed]
    R -->|Customer comments| T
```

## Design principles

1. **One front door.** Every request lands in one JSM project, whatever channel it came from. Work that bypasses the queue cannot be prioritised, measured or handed over.
2. **Ask for the right information up front.** Each request type has only the fields needed to act on it without a follow-up question.
3. **Priority comes from impact and urgency**, not from who shouts loudest.
4. **SLAs measure what employees feel**: how fast someone responds and how fast the problem is solved, in business hours.
5. **Automate the routine, keep judgement human.** Automation acknowledges, routes, reminds and closes. People decide on access, priorities and exceptions.
6. **Nothing depends on one person.** Queues, runbooks and checklists let anyone on the team pick up the work.

## Contents

| Path | What it covers |
|---|---|
| [docs/01-service-catalog.md](docs/01-service-catalog.md) | Portal groups, request types and the fields each one needs |
| [docs/02-queues-and-triage.md](docs/02-queues-and-triage.md) | Queues with JQL, priority matrix, daily queue review |
| [docs/03-sla-design.md](docs/03-sla-design.md) | SLA metrics, goals, calendar and conditions |
| [docs/04-automation.md](docs/04-automation.md) | Automation rules and why each one exists |
| [docs/05-slack-intake.md](docs/05-slack-intake.md) | Three ways to turn Slack messages into requests |
| [docs/06-access-management.md](docs/06-access-management.md) | Access requests, onboarding, role changes, offboarding, access reviews |
| [docs/07-reporting.md](docs/07-reporting.md) | KPIs and the monthly service review |
| [docs/08-health-check.md](docs/08-health-check.md) | Monthly and quarterly health check of the JSM site |
| [automation/rules/](automation/rules/) | Automation rules as readable specs (trigger, conditions, actions) |
| [templates/](templates/) | Access request, offboarding checklist, monthly service review |
| [scripts/](scripts/) | Python tools for the JSM REST API: create a request, SLA compliance report |

## Scripts

The scripts use the public Jira Cloud and JSM REST APIs with an API token.

```bash
cd scripts
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # fill in your site, email and API token

# Create a request on behalf of an employee (preview the payload first)
python create_request.py --request-type-id 12 --summary "New laptop for J. Smith" \
    --on-behalf-of jsmith@example.com --dry-run

# SLA compliance for last month
python sla_report.py --jql 'project = IT AND resolved >= startOfMonth(-1) AND resolved < startOfMonth()' \
    --csv sla-last-month.csv
```

Tests run without network access, locally and in GitHub Actions on every push:

```bash
cd scripts && pip install -r requirements-dev.txt && python -m pytest
```

## Adapting it

Start with the service catalog and the priority matrix, because queues, SLAs and automations all build on them. Rename the project key `IT`, statuses and request type names to match your site. The rule specs in `automation/rules/` describe each rule step by step, so they can be rebuilt in the JSM automation editor in a few minutes each.

## Author

Przemysław Ferkaluk, IT Operations & Technical Support Manager. [LinkedIn](https://www.linkedin.com/in/przemys%C5%82aw-ferkaluk-211904328/)

## License

[MIT](LICENSE)
