# MakerWorld API: 7 endpoints with pricing and code examples

Call 7 MakerWorld endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`makerworld/get-maker`](../models/makerworld/get-maker.md) | When a design card or search result gave you a maker uid. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=makerworld%2Fget-maker#inspect) |
| [`makerworld/get-model`](../models/makerworld/get-model.md) | After search_models, related_models or list_category returned a design id, or when the user pastes a… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=makerworld%2Fget-model#inspect) |
| [`makerworld/get-model-reviews`](../models/makerworld/get-model-reviews.md) | After get_model, to read what makers who printed the model report. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=makerworld%2Fget-model-reviews#inspect) |
| [`makerworld/list-category`](../models/makerworld/list-category.md) | For discovery without a keyword. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=makerworld%2Flist-category#inspect) |
| [`makerworld/related-models`](../models/makerworld/related-models.md) | To widen a shortlist from a known design id. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=makerworld%2Frelated-models#inspect) |
| [`makerworld/search-makers`](../models/makerworld/search-makers.md) | To resolve a maker name to a uid for get_maker. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=makerworld%2Fsearch-makers#inspect) |
| [`makerworld/search-models`](../models/makerworld/search-models.md) | Start here to find design ids from a product description. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=makerworld%2Fsearch-models#inspect) |

## Quick start

[Preview `makerworld/get-maker` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=makerworld%2Fget-maker) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "makerworld/get-maker", "uid": 3599505738}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
