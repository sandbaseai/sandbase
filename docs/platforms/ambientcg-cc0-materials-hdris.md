# ambientCG CC0 materials, HDRIs API: 4 endpoints with pricing and code examples

Call 4 ambientCG CC0 materials, HDRIs endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ambientcg/get-asset`](../models/ambientcg/get-asset.md) | A user names or pastes an asset (ambientcg.com/view?id=Metal049A, ambientcg.com/a/Bark016) or picked one from search_assets and wants… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ambientcg%2Fget-asset#inspect) |
| [`ambientcg/list-categories`](../models/ambientcg/list-categories.md) | Browsing what ambientCG has, or finding the category id to filter search_assets by. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ambientcg%2Flist-categories#inspect) |
| [`ambientcg/list-collections`](../models/ambientcg/list-collections.md) | Finding themed sets of matching assets for one scene. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ambientcg%2Flist-collections#inspect) |
| [`ambientcg/search-assets`](../models/ambientcg/search-assets.md) | Finding a texture, HDRI or model: 'worn metal 4K', 'sunset HDRI', 'paving stones'. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ambientcg%2Fsearch-assets#inspect) |

## Quick start

[Preview `ambientcg/get-asset` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ambientcg%2Fget-asset) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ambientcg/get-asset", "id": "Metal049A"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
