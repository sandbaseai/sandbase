# HKEXnews API: 6 endpoints with pricing and code examples

Call 6 HKEXnews endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`hkexnews-hk/get-document`](../models/hkexnews-hk/get-document.md) | Download (part of) a document URL returned by search_announcements, list_latest, list_ipo_applications or search_fulltext. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hkexnews-hk%2Fget-document#inspect) |
| [`hkexnews-hk/list-ipo-applications`](../models/hkexnews-hk/list-ipo-applications.md) | Who has applied to list on HKEX, and where their application proof or PHIP documents are. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hkexnews-hk%2Flist-ipo-applications#inspect) |
| [`hkexnews-hk/list-latest`](../models/hkexnews-hk/list-latest.md) | What was published on HKEX today or this week, without a stock filter. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hkexnews-hk%2Flist-latest#inspect) |
| [`hkexnews-hk/lookup-stock`](../models/hkexnews-hk/lookup-stock.md) | Before search_announcements when you know a stock code or company name but not the HKEXnews stock_id. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hkexnews-hk%2Flookup-stock#inspect) |
| [`hkexnews-hk/search-announcements`](../models/hkexnews-hk/search-announcements.md) | Announcements, prospectuses, circulars, results or any disclosure for a specific stock or headline category within a date range. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hkexnews-hk%2Fsearch-announcements#inspect) |
| [`hkexnews-hk/search-fulltext`](../models/hkexnews-hk/search-fulltext.md) | Search HKEXnews filing text using keywords or exact phrases. Get document URLs, match summaries, file sizes, and relevance rankings across… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hkexnews-hk%2Fsearch-fulltext#inspect) |

## Quick start

[Preview `hkexnews-hk/get-document` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=hkexnews-hk%2Fget-document) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hkexnews-hk/get-document", "url": "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0922/2026092200005.pdf"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
