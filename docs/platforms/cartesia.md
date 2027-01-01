# Cartesia API: 4 endpoints with pricing and code examples

Call 4 Cartesia endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`cartesia/get-doc`](../models/cartesia/get-doc.md) | Reading a specific Cartesia guide, model doc, or API overview page by slug or URL. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=cartesia%2Fget-doc#inspect) |
| [`cartesia/get-pricing`](../models/cartesia/get-pricing.md) | Checking current Cartesia usage pricing for TTS, STT, Infill, and Managed Voice Agents. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=cartesia%2Fget-pricing#inspect) |
| [`cartesia/list-models`](../models/cartesia/list-models.md) | Checking current Cartesia TTS (Sonic) and STT (Ink) model IDs, dated snapshots, supported languages, and release status. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=cartesia%2Flist-models#inspect) |
| [`cartesia/search-docs`](../models/cartesia/search-docs.md) | Finding Cartesia TTS, STT, Managed Agents, SDK, or integration documentation pages. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=cartesia%2Fsearch-docs#inspect) |

## Quick start

[Preview `cartesia/get-doc` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=cartesia%2Fget-doc) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cartesia/get-doc", "path": "get-started/overview"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
