# Epoch AI API: 3 endpoints with pricing and code examples

Call 3 Epoch AI endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`epoch/get-model`](../models/epoch/get-model.md) | Inspecting full training compute, hardware, parameters, cost, and references for a named AI model. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=epoch%2Fget-model#inspect) |
| [`epoch/search-gpu-clusters`](../models/epoch/search-gpu-clusters.md) | Finding AI data center clusters, GPU counts, H100-equivalent compute, power capacity, and hardware costs. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=epoch%2Fsearch-gpu-clusters#inspect) |
| [`epoch/search-models`](../models/epoch/search-models.md) | Finding AI models with training compute, parameter counts, hardware, and release dates from Epoch AI. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=epoch%2Fsearch-models#inspect) |

## Quick start

[Preview `epoch/get-model` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=epoch%2Fget-model) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "epoch/get-model", "name": "GPT-4.5"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
