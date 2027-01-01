# Higgsfield API Docs API: 6 endpoints with pricing and code examples

Call 6 Higgsfield API Docs endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`docs-higgsfield/get-model`](../models/docs-higgsfield/get-model.md) | To build or check a Higgsfield API request for a specific model: which endpoints a family offers, and the exact parameters, allowed values… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=docs-higgsfield%2Fget-model#inspect) |
| [`docs-higgsfield/get-page`](../models/docs-higgsfield/get-page.md) | To read primary Higgsfield API documentation: quickstart, authentication, request lifecycle, polling, webhooks, file uploads, errors, rate… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=docs-higgsfield%2Fget-page#inspect) |
| [`docs-higgsfield/list-endpoints`](../models/docs-higgsfield/list-endpoints.md) | For the shared API reference (request status, cancel) and a machine-readable view of the documented operations. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=docs-higgsfield%2Flist-endpoints#inspect) |
| [`docs-higgsfield/list-models`](../models/docs-higgsfield/list-models.md) | To see which models the Higgsfield API documents (Kling, Seedance, Wan, MiniMax, SOUL, Recraft and more) before choosing one. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=docs-higgsfield%2Flist-models#inspect) |
| [`docs-higgsfield/list-pages`](../models/docs-higgsfield/list-pages.md) | To see what the Higgsfield API docs cover (getting started, request lifecycle, SDKs, organizations, API reference, help) and pick a page… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=docs-higgsfield%2Flist-pages#inspect) |
| [`docs-higgsfield/search-docs`](../models/docs-higgsfield/search-docs.md) | To find which Higgsfield API docs page or model workflow covers a topic (authentication, polling, webhooks, uploads, rate limits, a… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=docs-higgsfield%2Fsearch-docs#inspect) |

## Quick start

[Preview `docs-higgsfield/get-model` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=docs-higgsfield%2Fget-model) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "docs-higgsfield/get-model", "model_param": "kling-3"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
