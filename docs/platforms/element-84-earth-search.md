# Element 84 Earth Search API: 1 endpoints with pricing and code examples

Call 1 Element 84 Earth Search endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`earth-search-aws-element84/scene-detail`](../models/earth-search-aws-element84/scene-detail.md) | When you need asset URLs or raster metadata for a scene id returned by search_scenes. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=earth-search-aws-element84%2Fscene-detail#inspect) |

## Quick start

[Preview `earth-search-aws-element84/scene-detail` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=earth-search-aws-element84%2Fscene-detail) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "earth-search-aws-element84/scene-detail", "scene_id": "S2A_T13TDE_20260904T175741_L2A"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
