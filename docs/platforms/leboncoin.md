# Leboncoin API: 2 endpoints with pricing and code examples

Call 2 Leboncoin endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`leboncoin/listing`](../models/leboncoin/listing.md) | Checking one listing found with search or pasted as a leboncoin.fr/ad/ URL: is it still online, and its price, description, photos and… | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=leboncoin%2Flisting#inspect) |
| [`leboncoin/search`](../models/leboncoin/search.md) | Finding second-hand goods, used cars, homes to buy or rent, commercial premises or businesses for sale in France, comparing asking prices,… | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=leboncoin%2Fsearch#inspect) |

## Quick start

[Preview `leboncoin/listing` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=leboncoin%2Flisting) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "leboncoin/listing", "listing_id": 3334646864}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
