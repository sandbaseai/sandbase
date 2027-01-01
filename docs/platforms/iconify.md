# Iconify API: 4 endpoints with pricing and code examples

Call 4 Iconify endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`iconify-design/get-collection`](../models/iconify-design/get-collection.md) | Listing the icon names and categories inside a specific icon set such as lucide, mdi, or tabler. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=iconify-design%2Fget-collection#inspect) |
| [`iconify-design/get-icons`](../models/iconify-design/get-icons.md) | Retrieving exact SVG markup and dimensions for specific icons once you know their collection prefix and icon names. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=iconify-design%2Fget-icons#inspect) |
| [`iconify-design/list-collections`](../models/iconify-design/list-collections.md) | Discovering available open-source icon libraries, licenses, and prefixes on Iconify. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=iconify-design%2Flist-collections#inspect) |
| [`iconify-design/search-icons`](../models/iconify-design/search-icons.md) | Finding vector icons by keyword across all Iconify icon sets or within a specific icon set prefix. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=iconify-design%2Fsearch-icons#inspect) |

## Quick start

[Preview `iconify-design/get-collection` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=iconify-design%2Fget-collection) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "iconify-design/get-collection", "prefix": "lucide"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
