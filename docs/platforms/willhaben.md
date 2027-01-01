# willhaben API: 5 endpoints with pricing and code examples

Call 5 willhaben endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`willhaben-at/filter-values`](../models/willhaben-at/filter-values.md) | Before a search that needs a code you do not have. | variable (reference: $0.001) |
| [`willhaben-at/listing`](../models/willhaben-at/listing.md) | Checking one listing found with a search or pasted as a willhaben.at link: is it still available, and its price, description, full photo… | variable (reference: $0.004) |
| [`willhaben-at/search-goods`](../models/willhaben-at/search-goods.md) | Finding or pricing used goods in Austria: electronics, furniture, clothing, sports gear and so on. | variable (reference: $0.004) |
| [`willhaben-at/search-homes`](../models/willhaben-at/search-homes.md) | Finding homes to rent or buy in an Austrian town, district or state. | variable (reference: $0.004) |
| [`willhaben-at/search-vehicles`](../models/willhaben-at/search-vehicles.md) | Finding or comparing cars, caravans and motorhomes for sale in Austria. | variable (reference: $0.004) |

## Quick start

[Preview `willhaben-at/filter-values` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=willhaben-at%2Ffilter-values) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "willhaben-at/filter-values", "filter": "locations"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
