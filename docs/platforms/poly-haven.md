# Poly Haven API: 3 endpoints with pricing and code examples

Call 3 Poly Haven endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`polyhaven/get-asset`](../models/polyhaven/get-asset.md) | Get metadata, licensing terms, and direct download URLs for a 3D asset, texture, or HDRI using an asset ID or URL, filtered by resolution… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=polyhaven%2Fget-asset#inspect) |
| [`polyhaven/list-categories`](../models/polyhaven/list-categories.md) | Pick a valid category for search_assets, or see how the library is organised. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=polyhaven%2Flist-categories#inspect) |
| [`polyhaven/search-assets`](../models/polyhaven/search-assets.md) | Find free CC0 assets for a render or game: "4k brick PBR textures", "sunset HDRIs", "wooden chair models", or everything in a category or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=polyhaven%2Fsearch-assets#inspect) |

## Quick start

[Preview `polyhaven/get-asset` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=polyhaven%2Fget-asset) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "polyhaven/get-asset", "id": "brick_wall_001"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
