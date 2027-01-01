# OVHcloud API: 4 endpoints with pricing and code examples

Call 4 OVHcloud endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ovhcloud/list-api-endpoints`](../models/ovhcloud/list-api-endpoints.md) | Discovering OVHcloud API paths, HTTP methods, response types, and lifecycle status. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=ovhcloud%2Flist-api-endpoints#inspect) |
| [`ovhcloud/list-api-models`](../models/ovhcloud/list-api-models.md) | Inspecting OVHcloud API object schemas, field counts, and enum types. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=ovhcloud%2Flist-api-models#inspect) |
| [`ovhcloud/list-cloud-catalog`](../models/ovhcloud/list-cloud-catalog.md) | Querying OVHcloud Public Cloud instance, GPU, AI, and storage pricing SKUs by subsidiary and keyword. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=ovhcloud%2Flist-cloud-catalog#inspect) |
| [`ovhcloud/list-vps-plans`](../models/ovhcloud/list-vps-plans.md) | Comparing OVHcloud VPS tiers, plan codes, and monthly pricing. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=ovhcloud%2Flist-vps-plans#inspect) |

## Quick start

[Preview `ovhcloud/list-api-endpoints` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ovhcloud%2Flist-api-endpoints) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ovhcloud/list-api-endpoints"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
