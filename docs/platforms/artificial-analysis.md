# Artificial Analysis API: 8 endpoints with pricing and code examples

Call 8 Artificial Analysis endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`artificial-analysis/cost-per-task`](../models/artificial-analysis/cost-per-task.md) | Get per-model cost-per-task data from the Artificial Analysis homepage. Returns Intelligence Index score, cost per task (USD) with… | [$0.05 per call](https://sandbaseai.github.io/cli/?model=artificial-analysis%2Fcost-per-task#inspect) |
| [`artificial-analysis/llm-providers-leaderboard`](../models/artificial-analysis/llm-providers-leaderboard.md) | Get the main LLM API Providers Leaderboard data, including all model endpoints and their performance metrics (speed, latency, price,… | [$0.01 per call](https://sandbaseai.github.io/cli/?model=artificial-analysis%2Fllm-providers-leaderboard#inspect) |
| [`artificial-analysis/models-list`](../models/artificial-analysis/models-list.md) | Get a list of all LLM models (one row per model variant, e.g. each effort level) with slug, display name, the release it belongs to… | [$0.02 per call](https://sandbaseai.github.io/cli/?model=artificial-analysis%2Fmodels-list#inspect) |
| [`artificial-analysis/search-models`](../models/artificial-analysis/search-models.md) | Search for models by name or slug. Performs client-side filtering against the full models list, matching the query string against model… | [$0.01 per call](https://sandbaseai.github.io/cli/?model=artificial-analysis%2Fsearch-models#inspect) |
| [`artificialanalysis/get-model`](../models/artificialanalysis/get-model.md) | When you have a model slug from search_models (or a pasted /models/{slug} URL) and need the full benchmark record. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=artificialanalysis%2Fget-model#inspect) |
| [`artificialanalysis/list-model-providers`](../models/artificialanalysis/list-model-providers.md) | To compare where to run a given model: prices and measured speed per provider. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=artificialanalysis%2Flist-model-providers#inspect) |
| [`artificialanalysis/search-models`](../models/artificialanalysis/search-models.md) | Start here to find a model's `slug` and `id` for get_model (pass both to read a specific reasoning effort) or list_model_providers, to… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=artificialanalysis%2Fsearch-models#inspect) |
| [`artificialanalysis/search-provider-endpoints`](../models/artificialanalysis/search-provider-endpoints.md) | To find the fastest or cheapest endpoint for a model, or all models a provider hosts. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=artificialanalysis%2Fsearch-provider-endpoints#inspect) |

## Quick start

[Preview `artificial-analysis/cost-per-task` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=artificial-analysis%2Fcost-per-task) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "artificial-analysis/cost-per-task"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
