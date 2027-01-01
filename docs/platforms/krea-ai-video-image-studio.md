# Krea AI Video & Image Studio API: 4 endpoints with pricing and code examples

Call 4 Krea AI Video & Image Studio endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`krea/get-doc`](../models/krea/get-doc.md) | Reading a specific Krea model API reference or user guide page by URL or docs path. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=krea%2Fget-doc#inspect) |
| [`krea/get-pricing`](../models/krea/get-pricing.md) | Checking current Krea subscription tiers, monthly/annual prices, compute units, and billing FAQ answers. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=krea%2Fget-pricing#inspect) |
| [`krea/list-models`](../models/krea/list-models.md) | Discovering supported generative AI models, categories, and API reference doc links on Krea. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=krea%2Flist-models#inspect) |
| [`krea/search-docs`](../models/krea/search-docs.md) | Finding Krea AI feature guides, model endpoints, or developer API docs matching a keyword or topic. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=krea%2Fsearch-docs#inspect) |

## Quick start

[Preview `krea/get-doc` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=krea%2Fget-doc) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "krea/get-doc", "url": "https://www.krea.ai/docs/api-reference/video/muse-video-2"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
