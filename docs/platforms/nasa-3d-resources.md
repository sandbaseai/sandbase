# NASA 3D Resources API: 2 endpoints with pricing and code examples

Call 2 NASA 3D Resources endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`science-nasa/get-model`](../models/science-nasa/get-model.md) | Getting the download URLs and credit line of a NASA model, printable or texture found with search_models or pasted as a… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=science-nasa%2Fget-model#inspect) |
| [`science-nasa/search-models`](../models/science-nasa/search-models.md) | Search NASA's 3D catalog by keyword, format, and category. Return model metadata, summaries, available file formats, thumbnail URLs, and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=science-nasa%2Fsearch-models#inspect) |

## Quick start

[Preview `science-nasa/get-model` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=science-nasa%2Fget-model) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "science-nasa/get-model", "slug": "advanced-composition-explorer"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
