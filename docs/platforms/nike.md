# Nike API: 6 endpoints with pricing and code examples

Call 6 Nike endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`nike/availability`](../models/nike/availability.md) | Stock bands per size for one style/color or a product family; no exact inventory counts. | about $0.01 per call |
| [`nike/product`](../models/nike/product.md) | One known style/color or a nike.com/t/ product URL. | about $0.01 per call |
| [`nike/review-summary`](../models/nike/review-summary.md) | Rating histogram and fit/comfort summary for a style; cheaper than paging reviews. | about $0.01 per call |
| [`nike/reviews`](../models/nike/reviews.md) | One page of recent public reviews; use review_summary for the histogram, review_photos for images. | about $0.01 per call |
| [`nike/search`](../models/nike/search.md) | Search Nike US products with query or browse path. | about $0.01 per call |
| [`nike/suggestions`](../models/nike/suggestions.md) | Autocomplete or popular searches; call before search when the query is uncertain. | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nike/availability"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
