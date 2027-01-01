# Framer Marketplace API: 3 endpoints with pricing and code examples

Call 3 Framer Marketplace endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`framer/get-marketplace-item`](../models/framer/get-marketplace-item.md) | Inspecting details of a specific Framer template, plugin, or component by URL or kind + slug. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=framer%2Fget-marketplace-item#inspect) |
| [`framer/list-plugins`](../models/framer/list-plugins.md) | Discovering Framer plugins for AI, MCP, CMS, SEO, analytics, or integrations. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=framer%2Flist-plugins#inspect) |
| [`framer/list-templates`](../models/framer/list-templates.md) | Discovering Framer website templates by category or search term. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=framer%2Flist-templates#inspect) |

## Quick start

[Preview `framer/get-marketplace-item` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=framer%2Fget-marketplace-item) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "framer/get-marketplace-item", "url": "https://www.framer.com/marketplace/templates/rec/"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
