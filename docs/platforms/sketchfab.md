# Sketchfab API: 3 endpoints with pricing and code examples

Call 3 Sketchfab endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`sketchfab/get-model`](../models/sketchfab/get-model.md) | Details and the credit line for a model found with search_models or pasted from sketchfab.com. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sketchfab%2Fget-model#inspect) |
| [`sketchfab/get-user`](../models/sketchfab/get-user.md) | Pull Sketchfab creator profiles, bios, account tiers, and model, collection, and follower counts using a username or profile URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sketchfab%2Fget-user#inspect) |
| [`sketchfab/search-models`](../models/sketchfab/search-models.md) | Search 3D models by query, tags, license, and face count. Get polygon counts, creator details, thumbnails, and attribution text. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sketchfab%2Fsearch-models#inspect) |

## Quick start

[Preview `sketchfab/get-model` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=sketchfab%2Fget-model) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sketchfab/get-model", "uid": "9aea3b516d3e4e169710049b32282670"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
