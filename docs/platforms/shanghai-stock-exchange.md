# Shanghai Stock Exchange API: 8 endpoints with pricing and code examples

Call 8 Shanghai Stock Exchange endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`sse-com-cn/company-announcements`](../models/sse-com-cn/company-announcements.md) | Regulatory filings and notices of one company; the pdf_url points at the document. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sse-com-cn%2Fcompany-announcements#inspect) |
| [`sse-com-cn/company-profile`](../models/sse-com-cn/company-profile.md) | Details of one listed company after finding its code with listed_stocks. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sse-com-cn%2Fcompany-profile#inspect) |
| [`sse-com-cn/delisted-stocks`](../models/sse-com-cn/delisted-stocks.md) | Delisted Shanghai companies and their delisting dates. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sse-com-cn%2Fdelisted-stocks#inspect) |
| [`sse-com-cn/listed-stocks`](../models/sse-com-cn/listed-stocks.md) | Enumerate or look up listed Shanghai stocks; the company_code feeds company_profile, company_announcements and quote. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sse-com-cn%2Flisted-stocks#inspect) |
| [`sse-com-cn/market-overview`](../models/sse-com-cn/market-overview.md) | Historical or latest month-end / year-end / daily counts of listed stocks per board and the market-wide trading statistics behind them. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sse-com-cn%2Fmarket-overview#inspect) |
| [`sse-com-cn/market-value-ranking`](../models/sse-com-cn/market-value-ranking.md) | The largest companies on a board by market capitalisation, today or on a past trading day. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sse-com-cn%2Fmarket-value-ranking#inspect) |
| [`sse-com-cn/quote`](../models/sse-com-cn/quote.md) | Current prices for Shanghai stocks (600000) or SSE indices (000001 SSE Composite, 000688 STAR 50). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sse-com-cn%2Fquote#inspect) |
| [`sse-com-cn/stock-statistics`](../models/sse-com-cn/stock-statistics.md) | Month-end or any-day counts of listed companies and stock lines (all stocks vs STAR; Main Board from 2021-12), especially for dates before… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sse-com-cn%2Fstock-statistics#inspect) |

## Quick start

[Preview `sse-com-cn/company-announcements` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=sse-com-cn%2Fcompany-announcements) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sse-com-cn/company-announcements", "security_code": "600000"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
