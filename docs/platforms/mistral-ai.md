# Mistral AI API: 5 endpoints with pricing and code examples

Call 5 Mistral AI endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`mistral/get-doc`](../models/mistral/get-doc.md) | Reading the full Markdown content of a Mistral AI documentation page discovered via search_docs. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=mistral%2Fget-doc#inspect) |
| [`mistral/get-model`](../models/mistral/get-model.md) | Getting exact API model IDs, context window, pricing, and supported features for a known Mistral model slug. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=mistral%2Fget-model#inspect) |
| [`mistral/get-pricing`](../models/mistral/get-pricing.md) | Comparing API pricing across Mistral AI models or checking current token/page/minute rates. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=mistral%2Fget-pricing#inspect) |
| [`mistral/list-models`](../models/mistral/list-models.md) | Discovering available Mistral AI models or finding a model slug to pass to get_model. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=mistral%2Flist-models#inspect) |
| [`mistral/search-docs`](../models/mistral/search-docs.md) | Finding relevant Mistral AI documentation pages before fetching full content with get_doc. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=mistral%2Fsearch-docs#inspect) |

## Quick start

[Preview `mistral/get-doc` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=mistral%2Fget-doc) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mistral/get-doc", "path": "admin/billing-usage/studio-pricing"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
