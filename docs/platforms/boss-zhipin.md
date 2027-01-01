# BOSS Zhipin API: 1 endpoints with pricing and code examples

Call 1 BOSS Zhipin endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`boss-zhipin/recommend-jobs`](../models/boss-zhipin/recommend-jobs.md) | Retrieve recommended and trending job listings from the BOSS直聘 homepage. | [$0.03 per call](https://sandbaseai.github.io/cli/?model=boss-zhipin%2Frecommend-jobs#inspect) |

## Quick start

[Preview `boss-zhipin/recommend-jobs` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=boss-zhipin%2Frecommend-jobs) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "boss-zhipin/recommend-jobs", "city": "100010000"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
