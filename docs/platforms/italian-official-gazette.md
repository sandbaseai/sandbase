# Italian Official Gazette API: 3 endpoints with pricing and code examples

Call 3 Italian Official Gazette endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`gazzettaufficiale-it/get-act`](../models/gazzettaufficiale-it/get-act.md) | Extracting the official metadata and full legal text of an act published in Gazzetta Ufficiale. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=gazzettaufficiale-it%2Fget-act#inspect) |
| [`gazzettaufficiale-it/get-issue`](../models/gazzettaufficiale-it/get-issue.md) | Inspecting the full table of contents of a specific Gazzetta Ufficiale issue. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=gazzettaufficiale-it%2Fget-issue#inspect) |
| [`gazzettaufficiale-it/list-latest-acts`](../models/gazzettaufficiale-it/list-latest-acts.md) | Listing or filtering the latest decrees, laws, court rulings, EU regulations, regional laws, or public procurement notices published in… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=gazzettaufficiale-it%2Flist-latest-acts#inspect) |

## Quick start

[Preview `gazzettaufficiale-it/get-act` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=gazzettaufficiale-it%2Fget-act) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "gazzettaufficiale-it/get-act", "url": "https://www.gazzettaufficiale.it/eli/id/2026/12/17/26G00250/SG"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
