# Kaspi.kz marketplace API: 8 endpoints with pricing and code examples

Call 8 Kaspi.kz marketplace endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`kaspi-kz/categories`](../models/kaspi-kz/categories.md) | Browse the catalogue structure or find the category code for a product family. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=kaspi-kz%2Fcategories#inspect) |
| [`kaspi-kz/cities`](../models/kaspi-kz/cities.md) | Turn a city name such as Almaty, Астана or Shymkent into the city_id the catalogue functions need. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=kaspi-kz%2Fcities#inspect) |
| [`kaspi-kz/merchant`](../models/kaspi-kz/merchant.md) | Check who a seller from `offers` or `search_products` is and how Kaspi rates them. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=kaspi-kz%2Fmerchant#inspect) |
| [`kaspi-kz/offers`](../models/kaspi-kz/offers.md) | Compare seller prices, discounts (price minus bonus) and bonuses for an exact product in a Kaspi city. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=kaspi-kz%2Foffers#inspect) |
| [`kaspi-kz/product`](../models/kaspi-kz/product.md) | Get the details and the city's headline price of a product whose SKU you know (from `search_products` or a kaspi.kz/shop/p/ URL). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=kaspi-kz%2Fproduct#inspect) |
| [`kaspi-kz/reviews`](../models/kaspi-kz/reviews.md) | Read what buyers say about a Kaspi product and how its ratings are distributed. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=kaspi-kz%2Freviews#inspect) |
| [`kaspi-kz/search-products`](../models/kaspi-kz/search-products.md) | Find Kaspi products (SKUs) by name, model or category in a given city before fetching `product` or `offers`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=kaspi-kz%2Fsearch-products#inspect) |
| [`kaspi-kz/suggest`](../models/kaspi-kz/suggest.md) | Expand a brand or model fragment into the search phrases Kaspi itself proposes before calling `search_products`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=kaspi-kz%2Fsuggest#inspect) |

## Quick start

[Preview `kaspi-kz/categories` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=kaspi-kz%2Fcategories) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kaspi-kz/categories"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
