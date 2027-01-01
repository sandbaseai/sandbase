# Floor & Decor API: 5 endpoints with pricing and code examples

Call 5 Floor & Decor endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`flooranddecor/find-stores`](../models/flooranddecor/find-stores.md) | Find a store id for get_store, or to price and filter products by store in search_products and get_product. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=flooranddecor%2Ffind-stores#inspect) |
| [`flooranddecor/get-product`](../models/flooranddecor/get-product.md) | After search_products or suggest returned a product id, or when the id is known from a product URL (the trailing -{id}.html). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=flooranddecor%2Fget-product#inspect) |
| [`flooranddecor/get-store`](../models/flooranddecor/get-store.md) | After find_stores, or when a store id is known from a /store/... | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=flooranddecor%2Fget-store#inspect) |
| [`flooranddecor/product-questions`](../models/flooranddecor/product-questions.md) | Read customer Q&A for a product id from search_products or get_product. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=flooranddecor%2Fproduct-questions#inspect) |
| [`flooranddecor/search-products`](../models/flooranddecor/search-products.md) | Start here to find product ids (and category slugs) for get_product and product_questions. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=flooranddecor%2Fsearch-products#inspect) |

## Quick start

[Preview `flooranddecor/find-stores` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=flooranddecor%2Ffind-stores) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "flooranddecor/find-stores", "query": "City, ST"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
