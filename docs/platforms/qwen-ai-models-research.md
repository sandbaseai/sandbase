# Qwen AI Models & Research API: 4 endpoints with pricing and code examples

Call 4 Qwen AI Models & Research endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`qwen/get-research-article`](../models/qwen/get-research-article.md) | Reading the full technical details, benchmarks, and usage notes of a Qwen research post returned by list_research. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=qwen%2Fget-research-article#inspect) |
| [`qwen/list-latest-releases`](../models/qwen/list-latest-releases.md) | Monitoring the most recent Qwen model launches and research announcements. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=qwen%2Flist-latest-releases#inspect) |
| [`qwen/list-models`](../models/qwen/list-models.md) | Checking the currently available Qwen flagship and multimodal models on Qwen Chat. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=qwen%2Flist-models#inspect) |
| [`qwen/list-research`](../models/qwen/list-research.md) | Searching Qwen's published research catalog by keyword or tag (Research, Open-Source, Release) and retrieving article IDs and… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=qwen%2Flist-research#inspect) |

## Quick start

[Preview `qwen/get-research-article` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=qwen%2Fget-research-article) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "qwen/get-research-article", "id": "qwen-image-edit-2511"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
