# ComfyUI Registry & Documentation API: 4 endpoints with pricing and code examples

Call 4 ComfyUI Registry & Documentation endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`comfy/get-doc`](../models/comfy/get-doc.md) | Reading ComfyUI tutorials, custom node developer guides, built-in node references, or Comfy Cloud documentation. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=comfy%2Fget-doc#inspect) |
| [`comfy/get-node`](../models/comfy/get-node.md) | Inspecting a specific ComfyUI Registry node pack by node_id or registry.comfy.org URL. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=comfy%2Fget-node#inspect) |
| [`comfy/list-nodes`](../models/comfy/list-nodes.md) | Browsing the ComfyUI Registry catalog of published custom nodes. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=comfy%2Flist-nodes#inspect) |
| [`comfy/search-nodes`](../models/comfy/search-nodes.md) | Finding ComfyUI custom nodes, extensions, and workflow packages by name, author, or functionality. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=comfy%2Fsearch-nodes#inspect) |

## Quick start

[Preview `comfy/get-doc` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=comfy%2Fget-doc) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "comfy/get-doc", "path": "get_started/cloud"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
