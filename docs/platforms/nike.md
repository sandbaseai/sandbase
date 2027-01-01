# Nike API: 6 endpoints with pricing and code examples

Call 6 Nike endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`nike/availability`](../models/nike/availability.md) | Stock bands per size for one style/color or a product family; no exact inventory counts. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nike%2Favailability#inspect) |
| [`nike/product`](../models/nike/product.md) | One known style/color or a nike.com/t/ product URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nike%2Fproduct#inspect) |
| [`nike/review-summary`](../models/nike/review-summary.md) | Rating histogram and fit/comfort summary for a style; cheaper than paging reviews. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nike%2Freview-summary#inspect) |
| [`nike/reviews`](../models/nike/reviews.md) | One page of recent public reviews; use review_summary for the histogram, review_photos for images. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nike%2Freviews#inspect) |
| [`nike/search`](../models/nike/search.md) | Search Nike US products with query or browse path. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nike%2Fsearch#inspect) |
| [`nike/suggestions`](../models/nike/suggestions.md) | Autocomplete or popular searches; call before search when the query is uncertain. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nike%2Fsuggestions#inspect) |

## Quick start

[Preview `nike/availability` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=nike%2Favailability) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nike/availability", "style_color": "IV6045-451"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
