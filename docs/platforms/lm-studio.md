# LM Studio API: 3 endpoints with pricing and code examples

Call 3 LM Studio endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`lmstudio/get-doc`](../models/lmstudio/get-doc.md) | Reading the full Markdown content of an LM Studio doc or `lms` CLI guide by path or lmstudio.ai/docs URL. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=lmstudio%2Fget-doc#inspect) |
| [`lmstudio/list-cli-guides`](../models/lmstudio/list-cli-guides.md) | Discovering all `lms` CLI commands for serving models, downloading/loading GGUF/MLX models, streaming logs, and headless operation. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=lmstudio%2Flist-cli-guides#inspect) |
| [`lmstudio/search-docs`](../models/lmstudio/search-docs.md) | Finding LM Studio docs pages for local model serving, OpenAI-compatible APIs, SDKs, integrations, and CLI usage. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=lmstudio%2Fsearch-docs#inspect) |

## Quick start

[Preview `lmstudio/get-doc` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=lmstudio%2Fget-doc) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lmstudio/get-doc", "path": "cli/serve/server-start"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
