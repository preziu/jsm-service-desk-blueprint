import pytest

from create_request import build_payload, main


def test_minimal_payload():
    assert build_payload("1", "12", "  Laptop is slow ") == {
        "serviceDeskId": "1",
        "requestTypeId": "12",
        "requestFieldValues": {"summary": "Laptop is slow"},
    }


def test_payload_with_description_and_on_behalf_of():
    payload = build_payload("1", "12", "New laptop", "Starts on Monday", "acc-123")
    assert payload["requestFieldValues"]["description"] == "Starts on Monday"
    assert payload["raiseOnBehalfOf"] == "acc-123"


def test_empty_description_is_left_out():
    payload = build_payload("1", "12", "New laptop", "   ")
    assert "description" not in payload["requestFieldValues"]


@pytest.mark.parametrize("summary", ["", "   ", "x" * 256])
def test_invalid_summary_is_rejected(summary):
    with pytest.raises(ValueError):
        build_payload("1", "12", summary)


def test_dry_run_prints_payload_without_api_call(capsys, monkeypatch):
    monkeypatch.delenv("JSM_SERVICE_DESK_ID", raising=False)
    code = main(["--service-desk-id", "3", "--request-type-id", "12",
                 "--summary", "Access to finance tool", "--on-behalf-of", "a@example.com", "--dry-run"])
    output = capsys.readouterr().out
    assert code == 0
    assert '"serviceDeskId": "3"' in output
    assert "<account ID of a@example.com>" in output
