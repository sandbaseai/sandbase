# Brave API: 10 endpoints with pricing and code examples

Call 10 Brave endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`brave/ai-mode`](../models/brave/ai-mode.md) | Get the AI-generated answer Brave Search shows for a query, with answer text, cited sources and location and language options. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=brave%2Fai-mode#inspect) |
| [`brave/images`](../models/brave/images.md) | Image Search from Brave. Returns the official Brave API response unchanged. | [$0.005 per call](https://sandbaseai.github.io/cli/?model=brave%2Fimages#inspect) |
| [`brave/llm-context`](../models/brave/llm-context.md) | LLM Context from Brave. Returns the official Brave API response unchanged. | [$0.005 per call](https://sandbaseai.github.io/cli/?model=brave%2Fllm-context#inspect) |
| [`brave/local-descriptions`](../models/brave/local-descriptions.md) | POI Descriptions from Brave. Returns the official Brave API response unchanged. | [$0.005 per call](https://sandbaseai.github.io/cli/?model=brave%2Flocal-descriptions#inspect) |
| [`brave/local-place-search`](../models/brave/local-place-search.md) | Place Search from Brave. Returns the official Brave API response unchanged. | [$0.005 per call](https://sandbaseai.github.io/cli/?model=brave%2Flocal-place-search#inspect) |
| [`brave/local-pois`](../models/brave/local-pois.md) | Local POIs from Brave. Returns the official Brave API response unchanged. | [$0.005 per call](https://sandbaseai.github.io/cli/?model=brave%2Flocal-pois#inspect) |
| [`brave/news`](../models/brave/news.md) | News Search from Brave. Returns the official Brave API response unchanged. | [$0.005 per call](https://sandbaseai.github.io/cli/?model=brave%2Fnews#inspect) |
| [`brave/videos`](../models/brave/videos.md) | Video Search from Brave. Returns the official Brave API response unchanged. | [$0.005 per call](https://sandbaseai.github.io/cli/?model=brave%2Fvideos#inspect) |
| [`brave/web`](../models/brave/web.md) | Web Search from Brave. Returns the official Brave API response unchanged. | [$0.005 per call](https://sandbaseai.github.io/cli/?model=brave%2Fweb#inspect) |
| [`brave/web-rich`](../models/brave/web-rich.md) | Rich Search from Brave. Returns the official Brave API response unchanged. | [$0.005 per call](https://sandbaseai.github.io/cli/?model=brave%2Fweb-rich#inspect) |

## Quick start

[Preview `brave/ai-mode` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=brave%2Fai-mode) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "brave/ai-mode", "q": "How does a heat pump work?"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
