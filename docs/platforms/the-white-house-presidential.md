# The White House Presidential API: 3 endpoints with pricing and code examples

Call 3 The White House Presidential endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`whitehouse/get-document`](../models/whitehouse/get-document.md) | Reading the full text of a specific whitehouse.gov executive order, presidential action, briefing, or fact sheet. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=whitehouse%2Fget-document#inspect) |
| [`whitehouse/list-actions`](../models/whitehouse/list-actions.md) | Tracking the latest US Executive Orders, Presidential Actions, White House fact sheets, and briefings. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=whitehouse%2Flist-actions#inspect) |
| [`whitehouse/search`](../models/whitehouse/search.md) | Searching across all White House presidential actions, executive orders, and official statements by topic or keyword. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=whitehouse%2Fsearch#inspect) |

## Quick start

[Preview `whitehouse/get-document` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=whitehouse%2Fget-document) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "whitehouse/get-document", "url": "https://www.whitehouse.gov/presidential-actions/2026/12/establishing-the-national-compact-to-defeat-violent-crime/"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
