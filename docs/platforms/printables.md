# Printables API: 7 endpoints with pricing and code examples

Call 7 Printables endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`printables/get-maker`](../models/printables/get-maker.md) | When a model card or detail gives a maker id and you need the maker's identity or reach. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=printables%2Fget-maker#inspect) |
| [`printables/get-model`](../models/printables/get-model.md) | When you have a model id or a printables.com/model/... | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=printables%2Fget-model#inspect) |
| [`printables/get-model-comments`](../models/printables/get-model-comments.md) | For user feedback and print experiences on a model you already identified. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=printables%2Fget-model-comments#inspect) |
| [`printables/list-categories`](../models/printables/list-categories.md) | To find a category id before browsing with list_models, or to map a model's category into the tree. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=printables%2Flist-categories#inspect) |
| [`printables/list-models`](../models/printables/list-models.md) | Use for charts and browsing rather than keyword search: category_id from list_categories or a model card, user_id from a maker or model… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=printables%2Flist-models#inspect) |
| [`printables/related-models`](../models/printables/related-models.md) | To widen from one known model to similar designs. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=printables%2Frelated-models#inspect) |
| [`printables/search-models`](../models/printables/search-models.md) | Start here when you have a topic or keyword (for example ashtray, Prusa MINI spool holder). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=printables%2Fsearch-models#inspect) |

## Quick start

[Preview `printables/get-maker` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=printables%2Fget-maker) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "printables/get-maker", "user_id": "62112"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
