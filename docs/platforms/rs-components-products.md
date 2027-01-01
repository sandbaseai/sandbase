# RS Components products API: 2 endpoints with pricing and code examples

Call 2 RS Components products endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`rs-online/get-product`](../models/rs-online/get-product.md) | Get specifications, datasheets, pricing tiers, and inventory schedules for an RS Components item using a stock number or product URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=rs-online%2Fget-product#inspect) |
| [`rs-online/search-products`](../models/rs-online/search-products.md) | Start here to find RS products or map a manufacturer part number to an RS stock number. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=rs-online%2Fsearch-products#inspect) |

## Quick start

[Preview `rs-online/get-product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=rs-online%2Fget-product) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "rs-online/get-product", "stock_number": "715-4081"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
