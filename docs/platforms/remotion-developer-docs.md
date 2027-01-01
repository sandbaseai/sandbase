# Remotion Developer Docs API: 3 endpoints with pricing and code examples

Call 3 Remotion Developer Docs endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`remotion/get-doc`](../models/remotion/get-doc.md) | Reading a specific Remotion guide, hook, CLI command, or API reference page. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=remotion%2Fget-doc#inspect) |
| [`remotion/get-llms-index`](../models/remotion/get-llms-index.md) | Getting a high-signal curated table of contents of core Remotion guides and API entry points. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=remotion%2Fget-llms-index#inspect) |
| [`remotion/list-docs`](../models/remotion/list-docs.md) | Discovering Remotion documentation URLs, API pages, or blog posts by section or keyword. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=remotion%2Flist-docs#inspect) |

## Quick start

[Preview `remotion/get-doc` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=remotion%2Fget-doc) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "remotion/get-doc", "path": "/docs/use-current-frame"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
