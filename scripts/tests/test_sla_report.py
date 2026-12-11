from sla_report import (
    SlaRow,
    build_rows,
    calendar_hours,
    parse_jira_datetime,
    percentile,
    sla_outcome,
    summarise,
)

HOUR = 3_600_000


def cycle(breached: bool, hours: float) -> dict:
    return {"breached": breached, "elapsedTime": {"millis": int(hours * HOUR)}}


def test_met_when_completed_within_goal():
    metric = {"name": "Time to first response", "completedCycles": [cycle(False, 1.5)]}
    assert sla_outcome(metric) == ("met", 1.5)


def test_breached_when_completed_cycle_breached():
    metric = {"completedCycles": [cycle(True, 6)]}
    assert sla_outcome(metric) == ("breached", 6.0)


def test_running_when_only_ongoing_cycle():
    metric = {"completedCycles": [], "ongoingCycle": {**cycle(False, 2), "paused": False}}
    assert sla_outcome(metric) == ("running", 2.0)


def test_reopened_request_counts_as_breached_if_any_cycle_breached():
    metric = {"completedCycles": [cycle(False, 1), cycle(True, 5)]}
    assert sla_outcome(metric) == ("breached", 6.0)


def test_no_goal_when_metric_has_no_cycles():
    assert sla_outcome({"name": "Time to resolution", "completedCycles": []}) == ("no goal", None)


def test_percentile_nearest_rank():
    values = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    assert percentile(values, 50) == 5
    assert percentile(values, 90) == 9
    assert percentile([], 50) is None


def test_parse_jira_datetime_formats():
    assert parse_jira_datetime("2026-11-03T09:15:22.123+0100").hour == 9
    assert parse_jira_datetime("2026-11-03T09:15:22+0100").minute == 15
    assert parse_jira_datetime(None) is None


def test_calendar_hours_between_created_and_resolved():
    assert calendar_hours("2026-11-03T09:00:00.000+0100", "2026-11-04T11:30:00.000+0100") == 26.5
    assert calendar_hours("2026-11-03T09:00:00.000+0100", None) is None


def row(sla: str, status: str, hours: float | None, priority: str = "Medium") -> SlaRow:
    return SlaRow("IT-1", "s", priority, "", "", sla, status, hours, None)


def test_summarise_compliance_and_times():
    rows = [
        row("TTR", "met", 2), row("TTR", "met", 4), row("TTR", "breached", 30),
        row("TTR", "running", 1), row("TTR", "no goal", None),
    ]
    result = summarise(rows)[("TTR",)]
    assert result["met"] == 2
    assert result["breached"] == 1
    assert result["running"] == 1
    assert result["compliance"] == 66.7
    assert result["median_hours"] == 4      # running requests are left out of times
    assert result["p90_hours"] == 30


def test_summarise_by_priority():
    rows = [row("TTR", "met", 2, "High"), row("TTR", "breached", 9, "Low")]
    result = summarise(rows, by_priority=True)
    assert result[("TTR", "High")]["compliance"] == 100.0
    assert result[("TTR", "Low")]["compliance"] == 0.0


def test_build_rows_from_api_shapes():
    issue = {
        "key": "IT-42",
        "fields": {
            "summary": "VPN does not connect",
            "priority": {"name": "High"},
            "created": "2026-11-03T09:00:00.000+0100",
            "resolutiondate": "2026-11-03T15:00:00.000+0100",
        },
    }
    metrics = [
        {"name": "Time to first response", "completedCycles": [cycle(False, 0.5)]},
        {"name": "Time to resolution", "completedCycles": [cycle(False, 6)]},
    ]
    rows = build_rows(issue, metrics)
    assert [r.sla for r in rows] == ["Time to first response", "Time to resolution"]
    assert rows[1].status == "met"
    assert rows[1].calendar_hours == 6.0
    assert rows[0].priority == "High"
