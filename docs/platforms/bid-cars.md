# bid.cars API: 4 endpoints with pricing and code examples

Call 4 bid.cars endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`bid-cars/get-lot`](../models/bid-cars/get-lot.md) | Read one lot in full after `search_lots`, or from a VIN or a bid.cars lot URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bid-cars%2Fget-lot#inspect) |
| [`bid-cars/makes-models`](../models/bid-cars/makes-models.md) | Discover valid `make` / `model` / `vehicle_type` values for `search_lots`, or count active lots per model. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bid-cars%2Fmakes-models#inspect) |
| [`bid-cars/search-lots`](../models/bid-cars/search-lots.md) | Browse or filter lots currently at auction; find the lot id or VIN for `get_lot` and `similar_sold_lots`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bid-cars%2Fsearch-lots#inspect) |
| [`bid-cars/similar-sold-lots`](../models/bid-cars/similar-sold-lots.md) | Price a lot against recent sales after `search_lots` or `get_lot`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bid-cars%2Fsimilar-sold-lots#inspect) |

## Quick start

[Preview `bid-cars/get-lot` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=bid-cars%2Fget-lot) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bid-cars/get-lot", "lot": "1-51374586"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
