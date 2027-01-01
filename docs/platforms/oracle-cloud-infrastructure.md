# Oracle Cloud Infrastructure API: 4 endpoints with pricing and code examples

Call 4 Oracle Cloud Infrastructure endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`apexapps-oracle/records-get`](../models/apexapps-oracle/records-get.md) | To price one OCI SKU by its part number (from `records_list`, `search` or Oracle's price list page). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=apexapps-oracle%2Frecords-get#inspect) |
| [`apexapps-oracle/records-list`](../models/apexapps-oracle/records-list.md) | To collect the whole OCI price panel for one currency page by page. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=apexapps-oracle%2Frecords-list#inspect) |
| [`apexapps-oracle/search`](../models/apexapps-oracle/search.md) | Search Oracle Cloud Infrastructure price lists by keyword and currency to retrieve matching part details, metric units, tiers, and unit… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=apexapps-oracle%2Fsearch#inspect) |
| [`apexapps-oracle/source-status`](../models/apexapps-oracle/source-status.md) | Before a collection to learn the current publication and hash, or to check whether the price list moved since the last snapshot. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=apexapps-oracle%2Fsource-status#inspect) |

## Quick start

[Preview `apexapps-oracle/records-get` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=apexapps-oracle%2Frecords-get) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "apexapps-oracle/records-get", "part_number": "B107951"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
