"""Create a Jira Service Management request on behalf of an employee.

This is the call that every intake channel ends with (Slack app, workflow tool,
form, script): the request is raised on behalf of the employee, so they get
the same portal notifications as if they had used the help center.

Example:
    python create_request.py --request-type-id 12 \
        --summary "New laptop for J. Smith" \
        --description "Starts on 3 March, needs a 14-inch laptop" \
        --on-behalf-of jsmith@example.com --dry-run
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from typing import Any

from jsm_client import JsmClient, load_env

MAX_SUMMARY_LENGTH = 255


def build_payload(
    service_desk_id: str,
    request_type_id: str,
    summary: str,
    description: str | None = None,
    on_behalf_of_account_id: str | None = None,
) -> dict[str, Any]:
    """Build the body for POST /rest/servicedeskapi/request."""
    summary = summary.strip()
    if not summary:
        raise ValueError("Summary cannot be empty.")
    if len(summary) > MAX_SUMMARY_LENGTH:
        raise ValueError(f"Summary is longer than {MAX_SUMMARY_LENGTH} characters.")
    if not str(service_desk_id).strip() or not str(request_type_id).strip():
        raise ValueError("Service desk ID and request type ID are required.")

    field_values: dict[str, Any] = {"summary": summary}
    if description and description.strip():
        field_values["description"] = description.strip()

    payload: dict[str, Any] = {
        "serviceDeskId": str(service_desk_id),
        "requestTypeId": str(request_type_id),
        "requestFieldValues": field_values,
    }
    if on_behalf_of_account_id:
        payload["raiseOnBehalfOf"] = on_behalf_of_account_id
    return payload


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--service-desk-id", default=os.environ.get("JSM_SERVICE_DESK_ID"),
                        help="Service desk ID (default: JSM_SERVICE_DESK_ID from .env)")
    parser.add_argument("--request-type-id", required=True, help="Request type ID")
    parser.add_argument("--summary", required=True)
    parser.add_argument("--description")
    parser.add_argument("--on-behalf-of", metavar="EMAIL",
                        help="Employee's email; the request is raised on their behalf")
    parser.add_argument("--dry-run", action="store_true",
                        help="Print the payload without calling the API")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    load_env()
    args = parse_args(sys.argv[1:] if argv is None else argv)
    if not args.service_desk_id:
        print("Set --service-desk-id or JSM_SERVICE_DESK_ID in .env.", file=sys.stderr)
        return 2

    if args.dry_run:
        placeholder = f"<account ID of {args.on_behalf_of}>" if args.on_behalf_of else None
        payload = build_payload(args.service_desk_id, args.request_type_id, args.summary,
                                args.description, placeholder)
        print(json.dumps(payload, indent=2, ensure_ascii=False))
        return 0

    client = JsmClient.from_env()
    account_id = None
    if args.on_behalf_of:
        account_id = client.find_account_id(args.on_behalf_of)
        if account_id is None:
            print(f"No unambiguous account found for {args.on_behalf_of}.", file=sys.stderr)
            return 1

    payload = build_payload(args.service_desk_id, args.request_type_id, args.summary,
                            args.description, account_id)
    created = client.create_request(payload)
    link = created.get("_links", {}).get("web", "")
    print(f"Created {created.get('issueKey')} {link}".strip())
    return 0


if __name__ == "__main__":
    sys.exit(main())
