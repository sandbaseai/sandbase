# Shopify API: 9 endpoints with pricing and code examples

Call 9 Shopify endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`shopify/catalog-lookup-catalog`](../models/shopify/catalog-lookup-catalog.md) | Look up 1–50 products using product_ids returned by search, or product URLs. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=shopify%2Fcatalog-lookup-catalog#inspect) |
| [`shopify/catalog-search-catalog`](../models/shopify/catalog-search-catalog.md) | Search products across Shopify merchants by query, such as trail running shoes under $150. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=shopify%2Fcatalog-search-catalog#inspect) |
| [`shopify/collections`](../models/shopify/collections.md) | List product collections from any public Shopify store using its domain. | [$0.097188 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=shopify%2Fcollections#inspect) |
| [`shopify/product`](../models/shopify/product.md) | Look up one product on any public Shopify store by its handle or product page URL and get title, vendor, type, tags, description, price… | [variable (reference: $0.00085)](https://sandbaseai.github.io/cli/?model=shopify%2Fproduct#inspect) |
| [`shopify/products`](../models/shopify/products.md) | List the products of any public Shopify store by its domain, a page at a time, with title, vendor, type, tags, price range, sale price,… | [variable (reference: $0.00085)](https://sandbaseai.github.io/cli/?model=shopify%2Fproducts#inspect) |
| [`shopify/search`](../models/shopify/search.md) | Search one public Shopify store's products by keyword with the store's own search and get its top matches with title, vendor, type, tags,… | [variable (reference: $0.00085)](https://sandbaseai.github.io/cli/?model=shopify%2Fsearch#inspect) |
| [`shopify/store`](../models/shopify/store.md) | Look up any public Shopify store by its domain and get its name, description, currency, country and city, the countries it ships to, its… | [variable (reference: $0.00085)](https://sandbaseai.github.io/cli/?model=shopify%2Fstore#inspect) |
| [`shopify/storefront-lookup-catalog`](../models/shopify/storefront-lookup-catalog.md) | Look up 1–10 product_ids within store_domain. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=shopify%2Fstorefront-lookup-catalog#inspect) |
| [`shopify/storefront-search-catalog`](../models/shopify/storefront-search-catalog.md) | Search products in a Shopify store by store_domain and query, or leave query empty to browse. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=shopify%2Fstorefront-search-catalog#inspect) |

## Quick start

[Preview `shopify/catalog-lookup-catalog` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=shopify%2Fcatalog-lookup-catalog) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "shopify/catalog-lookup-catalog", "product_ids": ["[]"]}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
