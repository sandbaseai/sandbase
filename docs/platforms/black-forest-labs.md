# Black Forest Labs API: 4 endpoints with pricing and code examples

Call 4 Black Forest Labs endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`bfl/get-doc`](../models/bfl/get-doc.md) | Reading the full Markdown content and section headings of a specific docs.bfl.ai API reference or guide. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=bfl%2Fget-doc#inspect) |
| [`bfl/get-pricing`](../models/bfl/get-pricing.md) | Checking per-image, per-second, or per-resolution salary-as-you-go pricing for Black Forest Labs FLUX models. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=bfl%2Fget-pricing#inspect) |
| [`bfl/list-models`](../models/bfl/list-models.md) | Discovering available FLUX model pages, research publications, or announcements on bfl.ai. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=bfl%2Flist-models#inspect) |
| [`bfl/search-docs`](../models/bfl/search-docs.md) | Finding FLUX API documentation pages for image generation, video, editing, finetuning, billing, or SDK guides. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=bfl%2Fsearch-docs#inspect) |

## Quick start

[Preview `bfl/get-doc` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=bfl%2Fget-doc) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bfl/get-doc", "path": "quick_start/introduction"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
