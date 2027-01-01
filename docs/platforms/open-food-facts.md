# Open Food Facts API: 5 endpoints with pricing and code examples

Call 5 Open Food Facts endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`openfoodfacts/get-product`](../models/openfoodfacts/get-product.md) | Fetch nutrition facts, ingredients, allergens, or Nutri-Score for a known barcode or Open Food Facts product URL. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=openfoodfacts%2Fget-product#inspect) |
| [`openfoodfacts/search-products`](../models/openfoodfacts/search-products.md) | Discover food products matching a brand, ingredient, or product name, then call get_product with a barcode for full nutrition facts. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=openfoodfacts%2Fsearch-products#inspect) |
| [`world-openfoodfacts/product`](../models/world-openfoodfacts/product.md) | You have a barcode (or a world.openfoodfacts.org product URL) and want its nutrition facts, ingredients, allergens or scores. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=world-openfoodfacts%2Fproduct#inspect) |
| [`world-openfoodfacts/search`](../models/world-openfoodfacts/search.md) | Search food products by query, brand, category, or Nutri-Score. Retrieve matching barcodes, nutrition facts per 100g, NOVA groups, and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=world-openfoodfacts%2Fsearch#inspect) |
| [`world-openfoodfacts/suggest`](../models/world-openfoodfacts/suggest.md) | Resolve a category, brand, label or country name the user typed into the taxonomy id before filtering with `search`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=world-openfoodfacts%2Fsuggest#inspect) |

## Quick start

[Preview `openfoodfacts/get-product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=openfoodfacts%2Fget-product) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openfoodfacts/get-product", "barcode": "3017620422003"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
