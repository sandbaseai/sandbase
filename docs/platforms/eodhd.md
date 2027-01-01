# EODHD API: 9 endpoints with pricing and code examples

Call 9 EODHD endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`eodhd/calendar-earnings`](../models/eodhd/calendar-earnings.md) | Find who reports earnings when, or one company's reported and upcoming earnings with actual EPS, consensus estimate, and surprise. | [variable (reference: $0.2)](https://sandbaseai.github.io/cli/?model=eodhd%2Fcalendar-earnings#inspect) |
| [`eodhd/calendar-ipos`](../models/eodhd/calendar-ipos.md) | List IPO filings, expected listings, and priced deals in a date window worldwide, with price range, offer price, shares, and deal status. | [variable (reference: $0.2)](https://sandbaseai.github.io/cli/?model=eodhd%2Fcalendar-ipos#inspect) |
| [`eodhd/corporate-actions-dividends`](../models/eodhd/corporate-actions-dividends.md) | List dividends paid by one stock or fund: ex-date, declaration, record and payment dates, adjusted and unadjusted amount, and currency. | [variable (reference: $0.2)](https://sandbaseai.github.io/cli/?model=eodhd%2Fcorporate-actions-dividends#inspect) |
| [`eodhd/corporate-actions-splits`](../models/eodhd/corporate-actions-splits.md) | List stock splits, reverse splits, and share reorganisations for one instrument with the exact ratio. | [variable (reference: $0.2)](https://sandbaseai.github.io/cli/?model=eodhd%2Fcorporate-actions-splits#inspect) |
| [`eodhd/exchanges-list`](../models/eodhd/exchanges-list.md) | List the exchanges EODHD covers, about 70, with the exchange code used as the ticker suffix, operating MICs, country, and currency. | [variable (reference: $0.2)](https://sandbaseai.github.io/cli/?model=eodhd%2Fexchanges-list#inspect) |
| [`eodhd/exchanges-symbols`](../models/eodhd/exchanges-symbols.md) | List every active or delisted ticker on one exchange, or check whether specific codes are covered there with symbols. | [variable (reference: $0.2)](https://sandbaseai.github.io/cli/?model=eodhd%2Fexchanges-symbols#inspect) |
| [`eodhd/fundamentals-company`](../models/eodhd/fundamentals-company.md) | Read company fundamentals for one listed stock, ETF, fund, or index on any of EODHD's 70+ exchanges, not only SEC filers: profile,… | [variable (reference: $0.2)](https://sandbaseai.github.io/cli/?model=eodhd%2Ffundamentals-company#inspect) |
| [`eodhd/prices-eod`](../models/eodhd/prices-eod.md) | Read daily, weekly, or monthly OHLCV history with a split- and dividend-adjusted close for one stock, ETF, fund, index, forex pair, or… | [variable (reference: $0.2)](https://sandbaseai.github.io/cli/?model=eodhd%2Fprices-eod#inspect) |
| [`eodhd/symbols-search`](../models/eodhd/symbols-search.md) | Resolve a company name, ticker, or ISIN to EODHD tickers, with exchange, type, country, currency, ISIN, primary-listing flag, and previous… | [variable (reference: $0.2)](https://sandbaseai.github.io/cli/?model=eodhd%2Fsymbols-search#inspect) |

## Quick start

[Preview `eodhd/calendar-earnings` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=eodhd%2Fcalendar-earnings) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eodhd/calendar-earnings"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
