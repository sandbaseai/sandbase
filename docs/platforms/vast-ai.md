# Vast.ai API: 4 endpoints with pricing and code examples

Call 4 Vast.ai endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`vast/get-doc`](../models/vast/get-doc.md) | Reading a specific Vast.ai guide, CLI reference, or REST API specification page. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=vast%2Fget-doc#inspect) |
| [`vast/gpu-pricing-summary`](../models/vast/gpu-pricing-summary.md) | Comparing live market pricing across GPU tiers on Vast.ai without scanning individual host listings. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=vast%2Fgpu-pricing-summary#inspect) |
| [`vast/search-docs`](../models/vast/search-docs.md) | Finding Vast.ai CLI, REST API, serverless, template, SSH, and pricing documentation. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=vast%2Fsearch-docs#inspect) |
| [`vast/search-gpu-offers`](../models/vast/search-gpu-offers.md) | Finding real-time GPU cloud instances, hourly prices, VRAM, DLPerf, bandwidth, and locations on Vast.ai. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=vast%2Fsearch-gpu-offers#inspect) |

## Quick start

[Preview `vast/get-doc` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=vast%2Fget-doc) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vast/get-doc", "path": "guides/get-started/quickstart"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
