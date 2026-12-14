# Shopify API: 8 endpoints with pricing and code examples

Call 8 Shopify endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`shopify/catalog-lookup-catalog`](../models/shopify/catalog-lookup-catalog.md) | Look up 1–50 products using product_ids returned by search, or product URLs. | about $0.01 per call |
| [`shopify/catalog-search-catalog`](../models/shopify/catalog-search-catalog.md) | Search products across Shopify merchants by query, such as trail running shoes under $150. | about $0.01 per call |
| [`shopify/product`](../models/shopify/product.md) | Look up one product on any public Shopify store by its handle or product page URL and get title, vendor, type, tags, description, price… | about $0.00085 per call |
| [`shopify/products`](../models/shopify/products.md) | List the products of any public Shopify store by its domain, a page at a time, with title, vendor, type, tags, price range, sale price,… | about $0.00085 per call |
| [`shopify/search`](../models/shopify/search.md) | Search one public Shopify store's products by keyword with the store's own search and get its top matches with title, vendor, type, tags,… | about $0.00085 per call |
| [`shopify/store`](../models/shopify/store.md) | Look up any public Shopify store by its domain and get its name, description, currency, country and city, the countries it ships to, its… | about $0.00085 per call |
| [`shopify/storefront-lookup-catalog`](../models/shopify/storefront-lookup-catalog.md) | Look up 1–10 product_ids within store_domain. | about $0.01 per call |
| [`shopify/storefront-search-catalog`](../models/shopify/storefront-search-catalog.md) | Search products in a Shopify store by store_domain and query, or leave query empty to browse. | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "shopify/catalog-lookup-catalog", "product_ids": ["[]"]}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
