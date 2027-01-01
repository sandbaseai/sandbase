# Foreplay API: 4 endpoints with pricing and code examples

Call 4 Foreplay endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`foreplay/ad-search`](../models/foreplay/ad-search.md) | Search the Foreplay library of live and past social ads from Facebook, Instagram, TikTok, YouTube and more by keyword, format, platform,… | [variable (reference: $0.0525)](https://sandbaseai.github.io/cli/?model=foreplay%2Fad-search#inspect) |
| [`foreplay/brand-ads`](../models/foreplay/brand-ads.md) | List the social ads a brand has run by Foreplay brand ID, with creative, copy, platforms, run dates and landing page, filtered by format,… | [variable (reference: $0.0525)](https://sandbaseai.github.io/cli/?model=foreplay%2Fbrand-ads#inspect) |
| [`foreplay/brand-analytics`](../models/foreplay/brand-analytics.md) | Get ad analytics for a brand by Foreplay brand ID: active and total ads, formats, platforms, launch cadence and longest-running creatives… | [variable (reference: $0.1225)](https://sandbaseai.github.io/cli/?model=foreplay%2Fbrand-analytics#inspect) |
| [`foreplay/brands-by-domain`](../models/foreplay/brands-by-domain.md) | Find the advertiser brands Foreplay tracks for a website domain, with brand ID, name, logo and ad counts, to use in brand ad lookups. | [variable (reference: $0.0175)](https://sandbaseai.github.io/cli/?model=foreplay%2Fbrands-by-domain#inspect) |

## Quick start

[Preview `foreplay/ad-search` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=foreplay%2Fad-search) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "foreplay/ad-search", "query": "running shoes", "limit": 3}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
