# Pichau API: 5 endpoints with pricing and code examples

Call 5 Pichau endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`pichau-com-br/category`](../models/pichau-com-br/category.md) | Get product cards, stock status, promotions, and filter facets for a Pichau department by providing a category path or URL with pagination… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=pichau-com-br%2Fcategory#inspect) |
| [`pichau-com-br/installments`](../models/pichau-com-br/installments.md) | After search/category/product, to show how a product can be paid in installments and the per-plan discounts. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=pichau-com-br%2Finstallments#inspect) |
| [`pichau-com-br/product`](../models/pichau-com-br/product.md) | For the full record of one product after search/category, by url_key or a pasted product URL (https://www.pichau.com.br/<url_key>). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=pichau-com-br%2Fproduct#inspect) |
| [`pichau-com-br/reviews`](../models/pichau-com-br/reviews.md) | After search/category/product, with the product's numeric id, to read what buyers say. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=pichau-com-br%2Freviews#inspect) |
| [`pichau-com-br/search`](../models/pichau-com-br/search.md) | Search the Pichau catalog using keywords and filters. Retrieve paginated product listings with stock status, pricing, ratings, promotions,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=pichau-com-br%2Fsearch#inspect) |

## Quick start

[Preview `pichau-com-br/category` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=pichau-com-br%2Fcategory) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pichau-com-br/category", "path": "hardware/placa-de-video"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
