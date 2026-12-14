# EODHD API: 9 endpoints with pricing and code examples

Call 9 EODHD endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`eodhd/calendar-earnings`](../models/eodhd/calendar-earnings.md) | Find who reports earnings when, or one company's reported and upcoming earnings with actual EPS, consensus estimate, and surprise. | about $0.2 per call |
| [`eodhd/calendar-ipos`](../models/eodhd/calendar-ipos.md) | List IPO filings, expected listings, and priced deals in a date window worldwide, with price range, offer price, shares, and deal status. | about $0.2 per call |
| [`eodhd/corporate-actions-dividends`](../models/eodhd/corporate-actions-dividends.md) | List dividends paid by one stock or fund: ex-date, declaration, record and payment dates, adjusted and unadjusted amount, and currency. | about $0.2 per call |
| [`eodhd/corporate-actions-splits`](../models/eodhd/corporate-actions-splits.md) | List stock splits, reverse splits, and share reorganisations for one instrument with the exact ratio. | about $0.2 per call |
| [`eodhd/exchanges-list`](../models/eodhd/exchanges-list.md) | List the exchanges EODHD covers, about 70, with the exchange code used as the ticker suffix, operating MICs, country, and currency. | about $0.2 per call |
| [`eodhd/exchanges-symbols`](../models/eodhd/exchanges-symbols.md) | List every active or delisted ticker on one exchange, or check whether specific codes are covered there with symbols. | about $0.2 per call |
| [`eodhd/fundamentals-company`](../models/eodhd/fundamentals-company.md) | Read company fundamentals for one listed stock, ETF, fund, or index on any of EODHD's 70+ exchanges, not only SEC filers: profile,… | about $0.2 per call |
| [`eodhd/prices-eod`](../models/eodhd/prices-eod.md) | Read daily, weekly, or monthly OHLCV history with a split- and dividend-adjusted close for one stock, ETF, fund, index, forex pair, or… | about $0.2 per call |
| [`eodhd/symbols-search`](../models/eodhd/symbols-search.md) | Resolve a company name, ticker, or ISIN to EODHD tickers, with exchange, type, country, currency, ISIN, primary-listing flag, and previous… | about $0.2 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eodhd/calendar-earnings"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
