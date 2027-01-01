# macOS Icon Gallery API: 4 endpoints with pricing and code examples

Call 4 macOS Icon Gallery endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`macosicongallery/get-icon`](../models/macosicongallery/get-icon.md) | Details and credits for an icon found with list_icons or list_collection_icons, or a pasted macosicongallery.com/icons/ URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=macosicongallery%2Fget-icon#inspect) |
| [`macosicongallery/list-collection-icons`](../models/macosicongallery/list-collection-icons.md) | Browse icons by color or category (which list_icons cannot filter), see an app's icon history from get_icon's app_id, or read a pasted… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=macosicongallery%2Flist-collection-icons#inspect) |
| [`macosicongallery/list-collections`](../models/macosicongallery/list-collections.md) | Find the slug of a color, category, year, designer, developer or app to pass to list_collection_icons or list_icons, or rank designers and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=macosicongallery%2Flist-collections#inspect) |
| [`macosicongallery/list-icons`](../models/macosicongallery/list-icons.md) | Find an app's icon or its history, list recent or year-filtered icons, or list a designer's or developer's icons. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=macosicongallery%2Flist-icons#inspect) |

## Quick start

[Preview `macosicongallery/get-icon` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=macosicongallery%2Fget-icon) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "macosicongallery/get-icon", "id": "disk-master-2026-10-22"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
