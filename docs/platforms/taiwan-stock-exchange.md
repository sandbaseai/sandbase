# Taiwan Stock Exchange API: 10 endpoints with pricing and code examples

Call 10 Taiwan Stock Exchange endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`twse-com-tw/daily-prices`](../models/twse-com-tw/daily-prices.md) | Historical daily execution prices for a stock or ETF. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=twse-com-tw%2Fdaily-prices#inspect) |
| [`twse-com-tw/etf-daily-summary`](../models/twse-com-tw/etf-daily-summary.md) | Whole-ETF-market snapshot for one date; empty on non-trading days. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=twse-com-tw%2Fetf-daily-summary#inspect) |
| [`twse-com-tw/etf-splits`](../models/twse-com-tw/etf-splits.md) | Corporate actions that change an ETF's raw price level; join on code and resume_date with daily_prices rows marked **. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=twse-com-tw%2Fetf-splits#inspect) |
| [`twse-com-tw/ex-dividends`](../models/twse-com-tw/ex-dividends.md) | Dividend and rights events with the exchange's reference prices; filter by stock_no for one security. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=twse-com-tw%2Fex-dividends#inspect) |
| [`twse-com-tw/list-etfs`](../models/twse-com-tw/list-etfs.md) | Enumerate ETF codes, or find which index an ETF tracks. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=twse-com-tw%2Flist-etfs#inspect) |
| [`twse-com-tw/monthly-prices`](../models/twse-com-tw/monthly-prices.md) | Month-by-month summary for a security; one call per year. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=twse-com-tw%2Fmonthly-prices#inspect) |
| [`twse-com-tw/search-securities`](../models/twse-com-tw/search-securities.md) | Resolve a company or ETF name to its TWSE security code before calling a per-security function; also validates that a code exists. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=twse-com-tw%2Fsearch-securities#inspect) |
| [`twse-com-tw/trading-calendar`](../models/twse-com-tw/trading-calendar.md) | Check whether a date is a TWSE trading day for the published year. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=twse-com-tw%2Ftrading-calendar#inspect) |
| [`twse-com-tw/upcoming-corporate-actions`](../models/twse-com-tw/upcoming-corporate-actions.md) | What corporate actions are scheduled next; no parameters. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=twse-com-tw%2Fupcoming-corporate-actions#inspect) |
| [`twse-com-tw/yearly-prices`](../models/twse-com-tw/yearly-prices.md) | Long-run annual summary for a security in one call. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=twse-com-tw%2Fyearly-prices#inspect) |

## Quick start

[Preview `twse-com-tw/daily-prices` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=twse-com-tw%2Fdaily-prices) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "twse-com-tw/daily-prices", "month": "2024-11", "stock_no": "00631L"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
