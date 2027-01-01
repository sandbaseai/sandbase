# Fly.io API: 4 endpoints with pricing and code examples

Call 4 Fly.io endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`fly/get-pricing`](../models/fly/get-pricing.md) | Checking current Fly.io Machine CPU/RAM, GPU, storage, or egress pricing. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=fly%2Fget-pricing#inspect) |
| [`fly/get-status`](../models/fly/get-status.md) | Checking whether Fly.io services, machines, or dashboard are operational. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=fly%2Fget-status#inspect) |
| [`fly/list-incidents`](../models/fly/list-incidents.md) | Reviewing recent outages, degradations, or maintenance on Fly.io. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=fly%2Flist-incidents#inspect) |
| [`fly/list-regions`](../models/fly/list-regions.md) | Selecting Fly.io deployment regions or checking Gateway and Managed Postgres availability. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=fly%2Flist-regions#inspect) |

## Quick start

[Preview `fly/get-pricing` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=fly%2Fget-pricing) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fly/get-pricing"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
