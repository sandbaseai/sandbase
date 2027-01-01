# UPCitemdb API: 3 endpoints with pricing and code examples

Call 3 UPCitemdb endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`upcitemdb/get-upc-page`](../models/upcitemdb/get-upc-page.md) | Reading a product's registration details, attributes table, and retailer price listings directly from upcitemdb.com HTML. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=upcitemdb%2Fget-upc-page#inspect) |
| [`upcitemdb/lookup-upc`](../models/upcitemdb/lookup-upc.md) | Resolving a UPC/EAN/GTIN barcode to product title, brand, category, specifications, and retailer offers. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=upcitemdb%2Flookup-upc#inspect) |
| [`upcitemdb/search-products`](../models/upcitemdb/search-products.md) | Finding UPC/EAN barcodes and price ranges for products matching a keyword or brand. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=upcitemdb%2Fsearch-products#inspect) |

## Quick start

[Preview `upcitemdb/get-upc-page` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=upcitemdb%2Fget-upc-page) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "upcitemdb/get-upc-page", "upc": "012993441012"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
