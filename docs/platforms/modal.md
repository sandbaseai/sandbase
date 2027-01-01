# Modal API: 3 endpoints with pricing and code examples

Call 3 Modal endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`modal/get-doc`](../models/modal/get-doc.md) | Reading a specific Modal guide, example, or API reference page by path or modal.com/docs URL. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=modal%2Fget-doc#inspect) |
| [`modal/get-pricing`](../models/modal/get-pricing.md) | Checking Modal's current GPU compute prices (B200, H200, H100, A100, L40S, A10, L4, T4) in USD per second and per hour. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=modal%2Fget-pricing#inspect) |
| [`modal/search-docs`](../models/modal/search-docs.md) | Finding Modal documentation pages on GPUs, sandboxes, volumes, web endpoints, CLI commands, and SDK reference. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=modal%2Fsearch-docs#inspect) |

## Quick start

[Preview `modal/get-doc` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=modal%2Fget-doc) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "modal/get-doc", "path": "guide/gpu"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
