"""SLA compliance report for Jira Service Management requests.

For every request matching a JQL query, reads its SLA metrics and reports,
per metric and per priority:
  - how many requests met or breached the goal (and how many are still running),
  - compliance = met / (met + breached),
  - median and 90th percentile of SLA time in business hours.

Optionally writes one CSV row per request and SLA metric, including the total
calendar time from creation to resolution.

Example:
    python sla_report.py \
        --jql 'project = IT AND resolved >= startOfMonth(-1) AND resolved < startOfMonth()' \
        --csv sla-last-month.csv
"""

from __future__ import annotations

import argparse
import csv
import math
import sys
from collections import defaultdict
from dataclasses import asdict, dataclass
from datetime import datetime
from typing import Any, Iterable

from jsm_client import JsmClient

FIELDS = ["summary", "priority", "created", "resolutiondate"]
MILLIS_PER_HOUR = 3_600_000


@dataclass
class SlaRow:
    key: str
    summary: str
    priority: str
    created: str
    resolved: str
    sla: str
    status: str  # met | breached | running | no goal
    sla_hours: float | None
    calendar_hours: float | None


def parse_jira_datetime(value: str | None) -> datetime | None:
    """Parse Jira timestamps such as 2026-11-03T09:15:22.123+0100."""
    if not value:
        return None
    for fmt in ("%Y-%m-%dT%H:%M:%S.%f%z", "%Y-%m-%dT%H:%M:%S%z"):
        try:
            return datetime.strptime(value, fmt)
        except ValueError:
            continue
    return datetime.fromisoformat(value)


def calendar_hours(created: str | None, resolved: str | None) -> float | None:
    start, end = parse_jira_datetime(created), parse_jira_datetime(resolved)
    if start is None or end is None:
        return None
    return round((end - start).total_seconds() / 3600, 2)


def sla_outcome(metric: dict[str, Any]) -> tuple[str, float | None]:
    """Return (status, SLA hours) for one SLA metric of one request.

    A metric counts as breached if any of its cycles breached, for example
    when a request was reopened and missed the goal the second time.
    SLA hours are the sum of elapsed business time over all cycles.
    """
    cycles = list(metric.get("completedCycles") or [])
    ongoing = metric.get("ongoingCycle")
    if ongoing:
        cycles.append(ongoing)
    if not cycles:
        return "no goal", None

    elapsed_millis = [c.get("elapsedTime", {}).get("millis") for c in cycles]
    known = [m for m in elapsed_millis if isinstance(m, (int, float))]
    hours = round(sum(known) / MILLIS_PER_HOUR, 2) if known else None

    if any(c.get("breached") for c in cycles):
        return "breached", hours
    if ongoing:
        return "running", hours
    return "met", hours


def percentile(values: list[float], pct: float) -> float | None:
    """Nearest-rank percentile; returns None for an empty list."""
    if not values:
        return None
    ordered = sorted(values)
    rank = max(1, math.ceil(pct / 100 * len(ordered)))
    return ordered[rank - 1]


def summarise(rows: Iterable[SlaRow], by_priority: bool = False) -> dict[tuple[str, ...], dict[str, Any]]:
    """Aggregate rows into counts, compliance and time percentiles."""
    groups: dict[tuple[str, ...], list[SlaRow]] = defaultdict(list)
    for row in rows:
        if row.status == "no goal":
            continue
        key = (row.sla, row.priority) if by_priority else (row.sla,)
        groups[key].append(row)

    summary: dict[tuple[str, ...], dict[str, Any]] = {}
    for key, group in sorted(groups.items()):
        met = sum(r.status == "met" for r in group)
        breached = sum(r.status == "breached" for r in group)
        running = sum(r.status == "running" for r in group)
        finished_hours = [r.sla_hours for r in group if r.status != "running" and r.sla_hours is not None]
        summary[key] = {
            "met": met,
            "breached": breached,
            "running": running,
            "compliance": round(met / (met + breached) * 100, 1) if met + breached else None,
            "median_hours": percentile(finished_hours, 50),
            "p90_hours": percentile(finished_hours, 90),
        }
    return summary


def build_rows(issue: dict[str, Any], metrics: list[dict[str, Any]]) -> list[SlaRow]:
    fields = issue.get("fields", {})
    priority = (fields.get("priority") or {}).get("name", "None")
    created, resolved = fields.get("created"), fields.get("resolutiondate")
    rows = []
    for metric in metrics:
        status, hours = sla_outcome(metric)
        rows.append(SlaRow(
            key=issue["key"],
            summary=fields.get("summary", ""),
            priority=priority,
            created=created or "",
            resolved=resolved or "",
            sla=metric.get("name", "Unnamed SLA"),
            status=status,
            sla_hours=hours,
            calendar_hours=calendar_hours(created, resolved),
        ))
    return rows


def format_summary(summary: dict[tuple[str, ...], dict[str, Any]]) -> str:
    def fmt(value: float | None, suffix: str = "") -> str:
        return "-" if value is None else f"{value}{suffix}"

    lines = [f"{'Group':<45} {'Met':>5} {'Breached':>9} {'Running':>8} {'Compliance':>11} {'Median h':>9} {'P90 h':>7}"]
    for key, s in summary.items():
        lines.append(
            f"{' / '.join(key):<45} {s['met']:>5} {s['breached']:>9} {s['running']:>8} "
            f"{fmt(s['compliance'], '%'):>11} {fmt(s['median_hours']):>9} {fmt(s['p90_hours']):>7}"
        )
    return "\n".join(lines)


def write_csv(rows: list[SlaRow], path: str) -> None:
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(SlaRow.__dataclass_fields__))
        writer.writeheader()
        writer.writerows(asdict(row) for row in rows)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="SLA compliance report for JSM requests")
    parser.add_argument("--jql", required=True, help="Which requests to include")
    parser.add_argument("--csv", help="Optional path for a CSV with one row per request and SLA")
    args = parser.parse_args(sys.argv[1:] if argv is None else argv)

    client = JsmClient.from_env()
    rows: list[SlaRow] = []
    for issue in client.search(args.jql, FIELDS):
        rows.extend(build_rows(issue, client.request_slas(issue["key"])))

    if not rows:
        print("No requests with SLA data matched the query.")
        return 0

    print(f"Requests: {len({r.key for r in rows})}\n")
    print("By SLA metric")
    print(format_summary(summarise(rows)))
    print("\nBy SLA metric and priority")
    print(format_summary(summarise(rows, by_priority=True)))

    if args.csv:
        write_csv(rows, args.csv)
        print(f"\nWrote {len(rows)} rows to {args.csv}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
