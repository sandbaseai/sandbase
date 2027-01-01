# FINN.no API: 5 endpoints with pricing and code examples

Call 5 FINN.no endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`finn-no/filter-values`](../models/finn-no/filter-values.md) | Before a search that needs a code you do not have. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=finn-no%2Ffilter-values#inspect) |
| [`finn-no/listing`](../models/finn-no/listing.md) | Checking one listing found with a search or pasted as a finn.no link: is it still available, and its price, description, photos and details. | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=finn-no%2Flisting#inspect) |
| [`finn-no/search-cars`](../models/finn-no/search-cars.md) | Finding or pricing used, new or leased cars and vans in Norway. | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=finn-no%2Fsearch-cars#inspect) |
| [`finn-no/search-goods`](../models/finn-no/search-goods.md) | Finding or pricing used goods in Norway: electronics, furniture, sports gear, clothes, collectibles, parts. | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=finn-no%2Fsearch-goods#inspect) |
| [`finn-no/search-homes`](../models/finn-no/search-homes.md) | Finding apartments and houses to buy or rent in Norway, comparing asking prices, or following recently sold homes (sale_status… | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=finn-no%2Fsearch-homes#inspect) |

## Quick start

[Preview `finn-no/filter-values` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=finn-no%2Ffilter-values) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "finn-no/filter-values", "filter": "locations"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
