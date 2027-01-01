# AI Models API: 5 endpoints with pricing and code examples

Call 5 AI Models endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ai-models/cloud-pricing-detail`](../models/ai-models/cloud-pricing-detail.md) | Look up token rates, context limits, deprecation dates, and supported capabilities for a specific deployment using its model key. | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=ai-models%2Fcloud-pricing-detail#inspect) |
| [`ai-models/cloud-vendors`](../models/ai-models/cloud-vendors.md) | List AI cloud platforms with model counts by capability and input token cost metrics. Filter by provider keyword and sort by model… | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=ai-models%2Fcloud-vendors#inspect) |
| [`ai-models/model-spec-detail`](../models/ai-models/model-spec-detail.md) | Look up technical specifications, context limits, and supported capabilities for an individual model using its provider and model… | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=ai-models%2Fmodel-spec-detail#inspect) |
| [`ai-models/model-specs`](../models/ai-models/model-specs.md) | List technical specifications, supported features, and token rate parameters for artificial intelligence models across hosting providers.… | [$0.012 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=ai-models%2Fmodel-specs#inspect) |
| [`ai-models/model-vendors`](../models/ai-models/model-vendors.md) | List AI model providers, their API endpoints, SDK configurations, and hosted model counts using optional search terms and sorting… | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=ai-models%2Fmodel-vendors#inspect) |

## Quick start

[Preview `ai-models/cloud-pricing-detail` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ai-models%2Fcloud-pricing-detail) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ai-models/cloud-pricing-detail", "model_key": "gpt-4o"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
