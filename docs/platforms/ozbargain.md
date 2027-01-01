# OzBargain API: 3 endpoints with pricing and code examples

Call 3 OzBargain endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ozbargain-com-au/get-deal`](../models/ozbargain-com-au/get-deal.md) | After list_deals or store_coupons, or when the user pastes an ozbargain.com.au/node/<id> URL, to get the coupon code, check whether a deal… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ozbargain-com-au%2Fget-deal#inspect) |
| [`ozbargain-com-au/list-deals`](../models/ozbargain-com-au/list-deals.md) | Start here for Australian deals, trending bargains, or deals in a category (computing, electrical-electronics, ...) or tag (camera, ...). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ozbargain-com-au%2Flist-deals#inspect) |
| [`ozbargain-com-au/store-coupons`](../models/ozbargain-com-au/store-coupons.md) | For coupon codes, promo codes or recent deals at one Australian store. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ozbargain-com-au%2Fstore-coupons#inspect) |

## Quick start

[Preview `ozbargain-com-au/get-deal` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ozbargain-com-au%2Fget-deal) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ozbargain-com-au/get-deal", "node_id": "990933"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
