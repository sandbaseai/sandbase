# RedFlagDeals API: 3 endpoints with pricing and code examples

Call 3 RedFlagDeals endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`redflagdeals/get-deal`](../models/redflagdeals/get-deal.md) | Reading a deal's details and what the community says about it (price-match notes, stock, YMMV reports). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=redflagdeals%2Fget-deal#inspect) |
| [`redflagdeals/hot-deals`](../models/redflagdeals/hot-deals.md) | Browsing current Canadian deals, coupon threads or freebies. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=redflagdeals%2Fhot-deals#inspect) |
| [`redflagdeals/search-deals`](../models/redflagdeals/search-deals.md) | Finding past or current Canadian deals for a product, brand or store. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=redflagdeals%2Fsearch-deals#inspect) |

## Quick start

[Preview `redflagdeals/get-deal` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=redflagdeals%2Fget-deal) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "redflagdeals/get-deal", "topic_id": 2837494}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
