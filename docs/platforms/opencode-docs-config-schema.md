# OpenCode Docs & Config Schema API: 3 endpoints with pricing and code examples

Call 3 OpenCode Docs & Config Schema endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`opencode/get-config-schema`](../models/opencode/get-config-schema.md) | Checking valid keys, types, and descriptions for opencode.jsonc configuration files. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=opencode%2Fget-config-schema#inspect) |
| [`opencode/get-doc`](../models/opencode/get-doc.md) | Reading a specific OpenCode guide such as config, agents, models, skills, mcp-servers, or permissions. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=opencode%2Fget-doc#inspect) |
| [`opencode/list-docs`](../models/opencode/list-docs.md) | Discovering OpenCode V2 documentation guides, configuration references, SDK pages, and CLI docs. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=opencode%2Flist-docs#inspect) |

## Quick start

[Preview `opencode/get-config-schema` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=opencode%2Fget-config-schema) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "opencode/get-config-schema"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
