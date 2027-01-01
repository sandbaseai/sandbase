# Marketstack API: 6 endpoints with pricing and code examples

Call 6 Marketstack endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`marketstack/corporate-actions-dividends`](../models/marketstack/corporate-actions-dividends.md) | Read the dividend history of one stock ticker: amount, ex-dividend, record, payment, and declaration dates, and frequency. | [variable (reference: $0.02)](https://sandbaseai.github.io/cli/?model=marketstack%2Fcorporate-actions-dividends#inspect) |
| [`marketstack/corporate-actions-splits`](../models/marketstack/corporate-actions-splits.md) | Read the stock split history of one ticker: the date, the ratio such as 4-for-1, and the numeric factor. | [variable (reference: $0.02)](https://sandbaseai.github.io/cli/?model=marketstack%2Fcorporate-actions-splits#inspect) |
| [`marketstack/exchanges-list`](../models/marketstack/exchanges-list.md) | Find a stock exchange and its MIC code, country, city, and website, or page through all of them. | [variable (reference: $0.02)](https://sandbaseai.github.io/cli/?model=marketstack%2Fexchanges-list#inspect) |
| [`marketstack/prices-eod`](../models/marketstack/prices-eod.md) | Read daily open, high, low, close, and volume for one stock ticker, with split and dividend adjusted values. | [variable (reference: $0.02)](https://sandbaseai.github.io/cli/?model=marketstack%2Fprices-eod#inspect) |
| [`marketstack/tickers-detail`](../models/marketstack/tickers-detail.md) | Read the company profile behind one ticker: sector, industry, employees, IPO date, key executives, addresses, website, and the exchanges… | [variable (reference: $0.2)](https://sandbaseai.github.io/cli/?model=marketstack%2Ftickers-detail#inspect) |
| [`marketstack/tickers-search`](../models/marketstack/tickers-search.md) | Resolve a company name or symbol fragment to Marketstack tickers, or list the tickers on one exchange, with flags for end-of-day and… | [variable (reference: $0.02)](https://sandbaseai.github.io/cli/?model=marketstack%2Ftickers-search#inspect) |

## Quick start

[Preview `marketstack/corporate-actions-dividends` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=marketstack%2Fcorporate-actions-dividends) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "marketstack/corporate-actions-dividends", "symbols": "AAPL"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
