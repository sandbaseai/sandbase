# Google Cloud API: 6 endpoints with pricing and code examples

Call 6 Google Cloud endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`cloudbilling-googleapis/records-get`](../models/cloudbilling-googleapis/records-get.md) | You have a SKU id from search, records_list, a SKU group page or a Cloud Billing export and want its current list price. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cloudbilling-googleapis%2Frecords-get#inspect) |
| [`cloudbilling-googleapis/records-list`](../models/cloudbilling-googleapis/records-list.md) | Collect every SKU of a service (`Compute Engine`, `Cloud Storage`, `BigQuery`) for a price panel. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cloudbilling-googleapis%2Frecords-list#inspect) |
| [`cloudbilling-googleapis/search`](../models/cloudbilling-googleapis/search.md) | Find SKUs by words in their description (`E2 Instance Core`, `Network Internet Egress`) or by service name. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cloudbilling-googleapis%2Fsearch#inspect) |
| [`cloudbilling-googleapis/sku-group`](../models/cloudbilling-googleapis/sku-group.md) | List member SKUs and service mappings for a Google Cloud SKU group using a group slug. Access SKU identifiers, descriptions, and group… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cloudbilling-googleapis%2Fsku-group#inspect) |
| [`cloudbilling-googleapis/sku-groups`](../models/cloudbilling-googleapis/sku-groups.md) | Enumerate the group slugs to feed sku_group. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cloudbilling-googleapis%2Fsku-groups#inspect) |
| [`cloudbilling-googleapis/source-status`](../models/cloudbilling-googleapis/source-status.md) | Before a collection run, to see whether the SKU group catalog changed; to list the group slugs use sku_groups. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cloudbilling-googleapis%2Fsource-status#inspect) |

## Quick start

[Preview `cloudbilling-googleapis/records-get` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=cloudbilling-googleapis%2Frecords-get) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cloudbilling-googleapis/records-get", "sku_id": "CF4E-A0C7-E3BF"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
