"""Minimal client for the Jira Cloud and Jira Service Management REST APIs.

Authentication uses an Atlassian account email and an API token
(https://id.atlassian.com/manage-profile/security/api-tokens).
Settings are read from environment variables or a local .env file.
"""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterator

import requests

REQUIRED_SETTINGS = ("JSM_SITE", "JSM_EMAIL", "JSM_API_TOKEN")


def load_env(path: str | Path = ".env") -> None:
    """Load KEY=VALUE lines from a .env file. Variables already set in the environment win."""
    env_file = Path(path)
    if not env_file.exists():
        return
    for raw_line in env_file.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


@dataclass
class JsmClient:
    site: str
    email: str
    api_token: str
    timeout: float = 30.0
    session: requests.Session = field(init=False, repr=False)

    def __post_init__(self) -> None:
        self.site = self.site.rstrip("/")
        self.session = requests.Session()
        self.session.auth = (self.email, self.api_token)
        self.session.headers.update({"Accept": "application/json"})

    @classmethod
    def from_env(cls) -> "JsmClient":
        load_env()
        missing = [name for name in REQUIRED_SETTINGS if not os.environ.get(name)]
        if missing:
            raise SystemExit(
                f"Missing settings: {', '.join(missing)}. Copy .env.example to .env and fill it in."
            )
        return cls(os.environ["JSM_SITE"], os.environ["JSM_EMAIL"], os.environ["JSM_API_TOKEN"])

    def _request(self, method: str, path: str, **kwargs: Any) -> Any:
        response = self.session.request(method, f"{self.site}{path}", timeout=self.timeout, **kwargs)
        if response.status_code >= 400:
            raise RuntimeError(f"{method} {path} failed with {response.status_code}: {response.text[:500]}")
        return response.json() if response.content else {}

    def find_account_id(self, email: str) -> str | None:
        """Return the account ID for an email address, or None if it is not unambiguous."""
        users = self._request("GET", "/rest/api/3/user/search", params={"query": email})
        for user in users:
            if user.get("emailAddress", "").lower() == email.lower():
                return user["accountId"]
        # Email addresses can be hidden by profile visibility settings.
        # A single match for the query is then the best available answer.
        if len(users) == 1:
            return users[0]["accountId"]
        return None

    def create_request(self, payload: dict[str, Any]) -> dict[str, Any]:
        return self._request("POST", "/rest/servicedeskapi/request", json=payload)

    def search(self, jql: str, fields: list[str], page_size: int = 100) -> Iterator[dict[str, Any]]:
        """Yield work items matching JQL, following nextPageToken pagination."""
        next_page_token: str | None = None
        while True:
            body: dict[str, Any] = {"jql": jql, "fields": fields, "maxResults": page_size}
            if next_page_token:
                body["nextPageToken"] = next_page_token
            data = self._request("POST", "/rest/api/3/search/jql", json=body)
            yield from data.get("issues", [])
            next_page_token = data.get("nextPageToken")
            if not next_page_token or data.get("isLast"):
                return

    def request_slas(self, issue_key: str) -> list[dict[str, Any]]:
        """Return all SLA metrics of a request, following page-based pagination."""
        values: list[dict[str, Any]] = []
        start = 0
        while True:
            data = self._request(
                "GET",
                f"/rest/servicedeskapi/request/{issue_key}/sla",
                params={"start": start, "limit": 50},
            )
            page = data.get("values", [])
            values.extend(page)
            if data.get("isLastPage", True) or not page:
                return values
            start += len(page)
