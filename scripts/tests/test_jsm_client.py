from jsm_client import JsmClient


def make_client(responses):
    client = JsmClient("https://example.atlassian.net/", "me@example.com", "token")
    calls = []

    def fake_request(method, path, **kwargs):
        calls.append((method, path, kwargs))
        return responses.pop(0)

    client._request = fake_request
    return client, calls


def test_site_trailing_slash_is_removed():
    client, _ = make_client([])
    assert client.site == "https://example.atlassian.net"


def test_search_follows_next_page_token():
    client, calls = make_client([
        {"issues": [{"key": "IT-1"}, {"key": "IT-2"}], "nextPageToken": "abc"},
        {"issues": [{"key": "IT-3"}], "isLast": True},
    ])
    keys = [issue["key"] for issue in client.search("project = IT", ["summary"])]
    assert keys == ["IT-1", "IT-2", "IT-3"]
    assert calls[1][2]["json"]["nextPageToken"] == "abc"


def test_request_slas_follows_pages():
    client, calls = make_client([
        {"values": [{"name": "A"}], "isLastPage": False},
        {"values": [{"name": "B"}], "isLastPage": True},
    ])
    assert [v["name"] for v in client.request_slas("IT-1")] == ["A", "B"]
    assert calls[1][2]["params"]["start"] == 1


def test_find_account_id_prefers_exact_email_match():
    client, _ = make_client([[
        {"accountId": "x", "emailAddress": "other@example.com"},
        {"accountId": "y", "emailAddress": "Jane@Example.com"},
    ]])
    assert client.find_account_id("jane@example.com") == "y"


def test_find_account_id_returns_none_when_ambiguous():
    client, _ = make_client([[{"accountId": "x"}, {"accountId": "y"}]])
    assert client.find_account_id("jane@example.com") is None
