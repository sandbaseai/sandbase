# Eastmoney Guba API: 2 endpoints with pricing and code examples

Call 2 Eastmoney Guba endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`guba/post-detail`](../models/guba/post-detail.md) | Get complete text and engagement statistics for a single Eastmoney Guba forum post using its web link. | [$0.025001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=guba%2Fpost-detail#inspect) |
| [`guba/stock-posts`](../models/guba/stock-posts.md) | List user discussions and metrics from a specific Eastmoney Guba stock forum using a stock or index code. | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=guba%2Fstock-posts#inspect) |

## Quick start

[Preview `guba/post-detail` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=guba%2Fpost-detail) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "guba/post-detail", "url": "https://guba.eastmoney.com/news,600519,1809125604.html"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
