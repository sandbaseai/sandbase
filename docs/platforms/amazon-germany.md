# Amazon Germany API: 5 endpoints with pricing and code examples

Call 5 Amazon Germany endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`amazon-de/offers`](../models/amazon-de/offers.md) | You need who sells and ships an ASIN and at what displayed price; the seller set depends on the delivery location amazon.de derives from… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-de%2Foffers#inspect) |
| [`amazon-de/product`](../models/amazon-de/product.md) | You have an ASIN or an amazon.de product URL and need the visible listing facts in one call. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-de%2Fproduct#inspect) |
| [`amazon-de/search`](../models/amazon-de/search.md) | You need ASINs for a keyword; then call product or offers on a result. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-de%2Fsearch#inspect) |
| [`amazon-de/suggestions`](../models/amazon-de/suggestions.md) | You want the storefront's own query completions for a partial keyword before searching. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-de%2Fsuggestions#inspect) |
| [`amazon-de/variations`](../models/amazon-de/variations.md) | You need the colour/size/style siblings of an ASIN; call product on a sibling for its price and stock. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-de%2Fvariations#inspect) |

## Quick start

[Preview `amazon-de/offers` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=amazon-de%2Foffers) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amazon-de/offers", "asin": "B07CNDW1TW"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
