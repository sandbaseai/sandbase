# BenchLM API: 3 endpoints with pricing and code examples

Call 3 BenchLM endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`benchlm/get-leaderboard`](../models/benchlm/get-leaderboard.md) | Comparing top AI models on the live BenchLM leaderboard by overall score, coding, agentic, reasoning, or API pricing. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=benchlm%2Fget-leaderboard#inspect) |
| [`benchlm/get-model-benchmarks`](../models/benchlm/get-model-benchmarks.md) | Retrieving benchmark scores (HumanEval, SWE-bench, GPQA, AIME, etc.) and source citations for a single AI model on benchlm.ai. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=benchlm%2Fget-model-benchmarks#inspect) |
| [`benchlm/search-models`](../models/benchlm/search-models.md) | Finding the exact BenchLM model slug before calling get_model_benchmarks. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=benchlm%2Fsearch-models#inspect) |

## Quick start

[Preview `benchlm/get-leaderboard` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=benchlm%2Fget-leaderboard) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "benchlm/get-leaderboard"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
