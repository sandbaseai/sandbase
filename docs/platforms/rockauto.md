# RockAuto API: 5 endpoints with pricing and code examples

Call 5 RockAuto endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`rockauto/get-part-detail`](../models/rockauto/get-part-detail.md) | After list_parts or search_part_number returned a partkey. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=rockauto%2Fget-part-detail#inspect) |
| [`rockauto/list-catalog-children`](../models/rockauto/list-catalog-children.md) | Traverse make -> year -> model -> engine (carcode) -> category -> part type; then call list_parts with carcode and parttype. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=rockauto%2Flist-catalog-children#inspect) |
| [`rockauto/list-parts`](../models/rockauto/list-parts.md) | After list_catalog_children gives a carcode and a parttype id (or suggest_vehicle plus a known part type id such as 1684 Brake Pad). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=rockauto%2Flist-parts#inspect) |
| [`rockauto/search-part-number`](../models/rockauto/search-part-number.md) | When you have a manufacturer part number (OEM or aftermarket) and want RockAuto's listings, prices and the partkey for get_part_detail. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=rockauto%2Fsearch-part-number#inspect) |
| [`rockauto/suggest-vehicle`](../models/rockauto/suggest-vehicle.md) | Start here to turn a vehicle description into a carcode for list_catalog_children or list_parts. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=rockauto%2Fsuggest-vehicle#inspect) |

## Quick start

[Preview `rockauto/get-part-detail` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=rockauto%2Fget-part-detail) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "rockauto/get-part-detail", "partkey": "495123"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
