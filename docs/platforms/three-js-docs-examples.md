# Three.js Docs & Examples API: 4 endpoints with pricing and code examples

Call 4 Three.js Docs & Examples endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`threejs/get-doc-page`](../models/threejs/get-doc-page.md) | Reading the exact constructor signature, properties, and methods of a Three.js class. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=threejs%2Fget-doc-page#inspect) |
| [`threejs/list-examples`](../models/threejs/list-examples.md) | Finding live Three.js example scenes and demo HTML URLs for a specific feature or technique. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=threejs%2Flist-examples#inspect) |
| [`threejs/list-manual`](../models/threejs/list-manual.md) | Discovering official Three.js conceptual guides and tutorials. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=threejs%2Flist-manual#inspect) |
| [`threejs/search-docs`](../models/threejs/search-docs.md) | Finding Three.js classes, properties, or methods before fetching a full API reference page. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=threejs%2Fsearch-docs#inspect) |

## Quick start

[Preview `threejs/get-doc-page` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=threejs%2Fget-doc-page) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "threejs/get-doc-page", "page": "WebGLRenderer"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
