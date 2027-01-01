# GitHub Status API: 4 endpoints with pricing and code examples

Call 4 GitHub Status endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`githubstatus/get-summary`](../models/githubstatus/get-summary.md) | Checking whether GitHub is operational or experiencing an outage across its services. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=githubstatus%2Fget-summary#inspect) |
| [`githubstatus/list-components`](../models/githubstatus/list-components.md) | Checking the live operational status of specific GitHub services. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=githubstatus%2Flist-components#inspect) |
| [`githubstatus/list-incidents`](../models/githubstatus/list-incidents.md) | Reviewing recent GitHub outages, checking active incidents, or filtering incidents by keyword, impact, or status. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=githubstatus%2Flist-incidents#inspect) |
| [`githubstatus/list-maintenances`](../models/githubstatus/list-maintenances.md) | Checking planned or recent GitHub maintenance windows. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=githubstatus%2Flist-maintenances#inspect) |

## Quick start

[Preview `githubstatus/get-summary` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=githubstatus%2Fget-summary) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "githubstatus/get-summary"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
