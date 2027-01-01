# Cloudflare System Status API: 4 endpoints with pricing and code examples

Call 4 Cloudflare System Status endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`cloudflarestatus/get-summary`](../models/cloudflarestatus/get-summary.md) | Quickly checking whether Cloudflare is experiencing an outage or degraded service and getting a summary of active incidents and… | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=cloudflarestatus%2Fget-summary#inspect) |
| [`cloudflarestatus/list-components`](../models/cloudflarestatus/list-components.md) | List Cloudflare products and edge PoP locations with their operational states and change timestamps. Filter results by status, query text,… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=cloudflarestatus%2Flist-components#inspect) |
| [`cloudflarestatus/list-incidents`](../models/cloudflarestatus/list-incidents.md) | Reviewing recent Cloudflare outages, investigating ongoing incidents, or filtering incidents by keyword, impact, or status. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=cloudflarestatus%2Flist-incidents#inspect) |
| [`cloudflarestatus/list-maintenances`](../models/cloudflarestatus/list-maintenances.md) | Checking planned Cloudflare PoP or service maintenance windows. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=cloudflarestatus%2Flist-maintenances#inspect) |

## Quick start

[Preview `cloudflarestatus/get-summary` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=cloudflarestatus%2Fget-summary) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cloudflarestatus/get-summary"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
