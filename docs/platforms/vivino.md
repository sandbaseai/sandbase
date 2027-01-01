# Vivino API: 4 endpoints with pricing and code examples

Call 4 Vivino endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`vivino/explore`](../models/vivino/explore.md) | The main way to find wine to buy: a red from Italy rated 4+ under 30 dollars, the best value Riesling, the cheapest champagne rated above 4. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=vivino%2Fexplore#inspect) |
| [`vivino/reviews`](../models/vivino/reviews.md) | What drinkers say about a wine found with `search`, `explore` or `wine`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=vivino%2Freviews#inspect) |
| [`vivino/search`](../models/vivino/search.md) | Finding a specific wine or producer by name and getting its `wine_id` for `wine` and `reviews`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=vivino%2Fsearch#inspect) |
| [`vivino/wine`](../models/vivino/wine.md) | Details on a wine found with `search` or `explore`, or on a pasted Vivino wine URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=vivino%2Fwine#inspect) |

## Quick start

[Preview `vivino/explore` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=vivino%2Fexplore) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vivino/explore", "countries": ["IT"], "min_rating": 4, "ship_to": "US", "wine_types": ["red"]}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
