# Ollama API: 6 endpoints with pricing and code examples

Call 6 Ollama endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ollama/library-models`](../models/ollama/library-models.md) | Enumerate official models (about 240) or filter them by a substring such as `embed`; community models are only reachable through… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ollama%2Flibrary-models#inspect) |
| [`ollama/model`](../models/ollama/model.md) | Read a model found by search_models or library_models; use model_tags for every tag and tag for one tag's layers and exact byte sizes. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ollama%2Fmodel#inspect) |
| [`ollama/model-tags`](../models/ollama/model-tags.md) | Compare a model's variants (quantisations, parameter sizes) or pick the tag to pass to tag / layer_metadata. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ollama%2Fmodel-tags#inspect) |
| [`ollama/namespace-models`](../models/ollama/namespace-models.md) | List what a publisher has uploaded; the namespace comes from a search card's `namespace`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ollama%2Fnamespace-models#inspect) |
| [`ollama/search-models`](../models/ollama/search-models.md) | Start here to find official and community models; take `namespace` and `model` from a card into model, model_tags and tag. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ollama%2Fsearch-models#inspect) |
| [`ollama/tag`](../models/ollama/tag.md) | Get exact download bytes and layer digests for a tag; pass a model layer's `short_digest` to layer_metadata for GGUF metadata such as… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ollama%2Ftag#inspect) |

## Quick start

[Preview `ollama/library-models` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ollama%2Flibrary-models) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ollama/library-models"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
