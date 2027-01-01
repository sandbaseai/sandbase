# eBay UK listings API: 1 endpoints with pricing and code examples

Call 1 eBay UK listings endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ebay-co-uk/listing`](../models/ebay-co-uk/listing.md) | You have an eBay item number or /itm/ URL and want the listing and who actually sells it. | [variable (reference: $0.02)](https://sandbaseai.github.io/cli/?model=ebay-co-uk%2Flisting#inspect) |

## Quick start

[Preview `ebay-co-uk/listing` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ebay-co-uk%2Flisting) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ebay-co-uk/listing", "item_id": "396404635803"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
