# Glassnode API: 4 endpoints with pricing and code examples

Call 4 Glassnode endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`glassnode/get-asset`](../models/glassnode/get-asset.md) | Confirm an asset id and see which data categories Glassnode covers for it before listing its metrics. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=glassnode%2Fget-asset#inspect) |
| [`glassnode/list-assets`](../models/glassnode/list-assets.md) | Find Glassnode's asset id for a coin or token by name, or list which assets have a data category. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=glassnode%2Flist-assets#inspect) |
| [`glassnode/list-metrics`](../models/glassnode/list-metrics.md) | Find all available metrics and workbench presets for a target asset. Filter catalog results by group, access tier, entry type, or keyword… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=glassnode%2Flist-metrics#inspect) |
| [`glassnode/list-outages`](../models/glassnode/list-outages.md) | Check whether Glassnode flags a caveat for a metric or asset before relying on its values (deprecated protocols, exchange balance… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=glassnode%2Flist-outages#inspect) |

## Quick start

[Preview `glassnode/get-asset` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=glassnode%2Fget-asset) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "glassnode/get-asset", "asset": "BTC"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
