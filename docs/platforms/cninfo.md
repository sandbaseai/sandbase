# Cninfo API: 8 endpoints with pricing and code examples

Call 8 Cninfo endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`cninfo-com-cn/get-announcement`](../models/cninfo-com-cn/get-announcement.md) | You have an announcement_id from list_announcements or search_announcements and need the canonical document URL and its metadata. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cninfo-com-cn%2Fget-announcement#inspect) |
| [`cninfo-com-cn/get-company-profile`](../models/cninfo-com-cn/get-company-profile.md) | Point-in-time issuer research: who the company is, what it does, who runs it and what it paid out. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cninfo-com-cn%2Fget-company-profile#inspect) |
| [`cninfo-com-cn/get-financial-statement`](../models/cninfo-com-cn/get-financial-statement.md) | Multi-year revenue, profit, asset or cash-flow figures for a Chinese listed company without opening the PDFs. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cninfo-com-cn%2Fget-financial-statement#inspect) |
| [`cninfo-com-cn/get-key-indicators`](../models/cninfo-com-cn/get-key-indicators.md) | Per-share and ratio metrics over five years for a Chinese listed company. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cninfo-com-cn%2Fget-key-indicators#inspect) |
| [`cninfo-com-cn/get-shareholders`](../models/cninfo-com-cn/get-shareholders.md) | Ownership evidence at a point in time: who held what at each report date. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cninfo-com-cn%2Fget-shareholders#inspect) |
| [`cninfo-com-cn/list-announcements`](../models/cninfo-com-cn/list-announcements.md) | Retrieve dated annual, half-year or quarterly reports and other filings of a Chinese issuer: stock_code=600519 with… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cninfo-com-cn%2Flist-announcements#inspect) |
| [`cninfo-com-cn/search-announcements`](../models/cninfo-com-cn/search-announcements.md) | Find filings mentioning a term (临床试验, 项目备案, a product or subsidiary name) across issuers, or search titles for '贵州茅台 年度报告'. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cninfo-com-cn%2Fsearch-announcements#inspect) |
| [`cninfo-com-cn/search-securities`](../models/cninfo-com-cn/search-securities.md) | Start here to turn a company name (茅台), pinyin (gzmt) or code (600519) into the stock_code and org_id the other functions take. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cninfo-com-cn%2Fsearch-securities#inspect) |

## Quick start

[Preview `cninfo-com-cn/get-announcement` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=cninfo-com-cn%2Fget-announcement) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cninfo-com-cn/get-announcement", "announcement_id": "1225114741"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
