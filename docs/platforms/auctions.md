# 公拍网 auctions API: 7 endpoints with pricing and code examples

Call 7 公拍网 auctions endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`gpai/get-announcement`](../models/gpai/get-announcement.md) | Reading the terms of an announced auction event. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gpai%2Fget-announcement#inspect) |
| [`gpai/get-asset-lot`](../models/gpai/get-asset-lot.md) | Reading the full terms and current state of a lot found with search_asset_lots or pasted as a zc/detail URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gpai%2Fget-asset-lot#inspect) |
| [`gpai/get-rule`](../models/gpai/get-rule.md) | Get full text and metadata for 公拍网 platform rules and help articles by rule ID or URL. Returns HTML content, plain text, categories, and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gpai%2Fget-rule#inspect) |
| [`gpai/list-announcements`](../models/gpai/list-announcements.md) | Upcoming auction events across houses; the announcement_id feeds get_announcement. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gpai%2Flist-announcements#inspect) |
| [`gpai/list-rules`](../models/gpai/list-rules.md) | Discovering which trading rules the platform posts before reading them with get_rule. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gpai%2Flist-rules#inspect) |
| [`gpai/search-asset-lots`](../models/gpai/search-asset-lots.md) | Finding lots to bid on or to monitor; the item_id it returns feeds get_asset_lot. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gpai%2Fsearch-asset-lots#inspect) |
| [`gpai/search-judicial-lots`](../models/gpai/search-judicial-lots.md) | Court-ordered disposals (vehicles, property, equity). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gpai%2Fsearch-judicial-lots#inspect) |

## Quick start

[Preview `gpai/get-announcement` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=gpai%2Fget-announcement) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "gpai/get-announcement", "announcement_id": "87925"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
