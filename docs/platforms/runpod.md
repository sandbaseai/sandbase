# RunPod API: 4 endpoints with pricing and code examples

Call 4 RunPod endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`runpod/get-doc`](../models/runpod/get-doc.md) | Extracting full technical guidance from a specific docs.runpod.io URL or path. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=runpod%2Fget-doc#inspect) |
| [`runpod/list-cpu-flavors`](../models/runpod/list-cpu-flavors.md) | Checking RunPod CPU pod families (Compute-Optimized, General Purpose, Memory-Optimized). | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=runpod%2Flist-cpu-flavors#inspect) |
| [`runpod/list-gpu-pricing`](../models/runpod/list-gpu-pricing.md) | Comparing RunPod GPU cloud pricing (H100, A100, MI300X, RTX 4090, etc.) by VRAM or cloud tier. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=runpod%2Flist-gpu-pricing#inspect) |
| [`runpod/search-docs`](../models/runpod/search-docs.md) | Finding RunPod documentation URLs for Pods, Serverless, CLI, API reference, or billing. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=runpod%2Fsearch-docs#inspect) |

## Quick start

[Preview `runpod/get-doc` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=runpod%2Fget-doc) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "runpod/get-doc", "path": "pods/overview"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
