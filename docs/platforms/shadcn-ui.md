# shadcn/ui API: 4 endpoints with pricing and code examples

Call 4 shadcn/ui endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`shadcn/get-color-palette`](../models/shadcn/get-color-palette.md) | Use to retrieve official shadcn/ui light and dark theme CSS tokens for a base color. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=shadcn%2Fget-color-palette#inspect) |
| [`shadcn/get-component`](../models/shadcn/get-component.md) | Use when you need the actual source code, dependencies, and file paths for a specific shadcn/ui component. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=shadcn%2Fget-component#inspect) |
| [`shadcn/search-components`](../models/shadcn/search-components.md) | Use to discover available shadcn/ui components and get their exact slug for get_component. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=shadcn%2Fsearch-components#inspect) |
| [`shadcn/search-registries`](../models/shadcn/search-registries.md) | Use to discover third-party shadcn-compatible component libraries and registries. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=shadcn%2Fsearch-registries#inspect) |

## Quick start

[Preview `shadcn/get-color-palette` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=shadcn%2Fget-color-palette) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "shadcn/get-color-palette", "color": "slate"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
