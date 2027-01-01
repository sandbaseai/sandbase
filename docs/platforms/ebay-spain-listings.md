# eBay Spain listings API: 3 endpoints with pricing and code examples

Call 3 eBay Spain listings endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ebay-es/listing`](../models/ebay-es/listing.md) | You have an eBay item number or /itm/ URL and want the listing and who actually sells it. | [variable (reference: $0.02)](https://sandbaseai.github.io/cli/?model=ebay-es%2Flisting#inspect) |
| [`ebay-es/search`](../models/ebay-es/search.md) | You want listings on eBay.es matching keywords, optionally new or used, Buy It Now or auction, sorted by price or recency. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ebay-es%2Fsearch#inspect) |
| [`ebay-es/seller-profile`](../models/ebay-es/seller-profile.md) | You have a seller user id (from listing) and want their seller-wide reputation and sales volume. | [variable (reference: $0.02)](https://sandbaseai.github.io/cli/?model=ebay-es%2Fseller-profile#inspect) |

## Quick start

[Preview `ebay-es/listing` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ebay-es%2Flisting) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ebay-es/listing", "item_id": "326359190949"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
