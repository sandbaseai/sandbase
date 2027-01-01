# LLM Stats API: 4 endpoints with pricing and code examples

Call 4 LLM Stats endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`llm-stats/get-model`](../models/llm-stats/get-model.md) | Reading a specific AI model's official summary, organization, release date, and details by model_id or URL. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=llm-stats%2Fget-model#inspect) |
| [`llm-stats/list-benchmarks`](../models/llm-stats/list-benchmarks.md) | List AI model evaluation benchmarks tracked by LLM Stats with descriptions and URLs. Filter results by category keyword, text query, or… | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=llm-stats%2Flist-benchmarks#inspect) |
| [`llm-stats/list-leaderboard`](../models/llm-stats/list-leaderboard.md) | Comparing top LLMs by intelligence score, context length, pricing, organization, or open-source availability. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=llm-stats%2Flist-leaderboard#inspect) |
| [`llm-stats/list-pricing`](../models/llm-stats/list-pricing.md) | Comparing LLM token pricing, score rank, and provider counts across models. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=llm-stats%2Flist-pricing#inspect) |

## Quick start

[Preview `llm-stats/get-model` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=llm-stats%2Fget-model) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "llm-stats/get-model", "model_id": "deepseek-v4.1-flash-1214"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
