# Kenney API: 3 endpoints with pricing and code examples

Call 3 Kenney endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`kenney-nl/get-asset`](../models/kenney-nl/get-asset.md) | Get details for a Kenney game asset pack using its slug or page URL. Retrieve metadata, preview images, license info, and direct zip… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=kenney-nl%2Fget-asset#inspect) |
| [`kenney-nl/latest-assets`](../models/kenney-nl/latest-assets.md) | One cheap request to see what is new; feed items carry the slug for get_asset. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=kenney-nl%2Flatest-assets#inspect) |
| [`kenney-nl/search-assets`](../models/kenney-nl/search-assets.md) | Start here to find pack slugs for get_asset. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=kenney-nl%2Fsearch-assets#inspect) |

## Quick start

[Preview `kenney-nl/get-asset` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=kenney-nl%2Fget-asset) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kenney-nl/get-asset", "slug": "brick-kit"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
