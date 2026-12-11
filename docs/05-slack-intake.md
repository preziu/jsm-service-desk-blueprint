# Slack intake

In companies that live in Slack, most IT questions start as a direct message or a post in a channel. If those messages never become requests, the team cannot prioritise them, measure them or hand them over. The goal is not to stop people writing in Slack, but to make every Slack request land in the same JSM queue.

## Three ways to do it

| Option | How it works | Good for | Watch out for |
|---|---|---|---|
| **Native JSM chat integration for Slack** | A dedicated Slack channel is connected to the service project. Messages become requests; agents reply from Slack or JSM. | Fastest setup, no extra tools | Less control over which messages become requests and which request type they get |
| **Workflow tool (e.g. Zapier, Make)** | A trigger in Slack (message in `#it-help`, an emoji reaction, a message shortcut) creates a JSM request and replies in the thread with the request key and link. | Choosing exactly which messages become requests; mapping to request types | Each zap is another moving part to monitor; task limits on paid plans |
| **Small custom Slack app** | A shortcut or slash command opens a short form; a small service calls the JSM API. | Full control, consistent forms | Someone has to own and host the code |

[`scripts/create_request.py`](../scripts/create_request.py) shows the API call all three approaches end with: creating a request **on behalf of** the employee.

## Details that make it work

- **Raise the request on behalf of the employee**, not as the integration user. The employee then gets the same portal notifications and can follow the request.
- **Map the Slack user to the JSM customer by email address.** The script looks up the account by email and passes its account ID.
- **Reply in the Slack thread** with the request key and link, so the conversation moves to the request.
- **One front door.** Agree in the team that direct messages to individual IT people are answered with a link to `#it-help` or the portal, politely and every time. Otherwise the side channel grows back.
- **Measure it.** Track the share of requests by channel in the [monthly review](07-reporting.md). A falling share of portal requests is fine; a growing number of "I asked on Slack last week" is not.
