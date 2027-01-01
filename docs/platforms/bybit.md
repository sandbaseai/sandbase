# Bybit API: 12 endpoints with pricing and code examples

Call 12 Bybit endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`bybit/derivatives-symbols`](../models/bybit/derivatives-symbols.md) | A lightweight symbol universe for discovering derivatives symbol names (filter with `query`). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bybit%2Fderivatives-symbols#inspect) |
| [`bybit/funding-history`](../models/bybit/funding-history.md) | Funding rate history for a perpetual. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bybit%2Ffunding-history#inspect) |
| [`bybit/instrument`](../models/bybit/instrument.md) | After `prices` or `search` gave you a symbol, to read its trading rules. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bybit%2Finstrument#inspect) |
| [`bybit/klines`](../models/bybit/klines.md) | Price history for a derivatives symbol. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bybit%2Fklines#inspect) |
| [`bybit/open-interest`](../models/bybit/open-interest.md) | Open interest trend for a perpetual. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bybit%2Fopen-interest#inspect) |
| [`bybit/premium-index`](../models/bybit/premium-index.md) | To see the recent premium of a perpetual over its index. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bybit%2Fpremium-index#inspect) |
| [`bybit/prices`](../models/bybit/prices.md) | The quickest read of mark price and index price for a known derivatives symbol such as KORUUSDT or SOXLUSDT. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bybit%2Fprices#inspect) |
| [`bybit/search`](../models/bybit/search.md) | Start here to turn a ticker, coin or company name into Bybit symbol names: USDT_PERPETUAL.KORUUSDT -> KORUUSDT for… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bybit%2Fsearch#inspect) |
| [`bybit/spot-klines`](../models/bybit/spot-klines.md) | Spot or tokenized-stock price history. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bybit%2Fspot-klines#inspect) |
| [`bybit/tickers`](../models/bybit/tickers.md) | Last price and 24h change for spot, derivatives (future) and option symbols in one call, from the web app's aggregated tickers endpoint. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bybit%2Ftickers#inspect) |
| [`bybit/tokenized-stocks`](../models/bybit/tokenized-stocks.md) | Discover tokenized stock symbols (SOXL-US, NVDA-US) and their prices; filter with `query` on ticker or company name. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bybit%2Ftokenized-stocks#inspect) |
| [`bybit/tradfi-tickers`](../models/bybit/tradfi-tickers.md) | Discover TradFi symbols (XAUUSD, EURUSD, SOXL.s) and read their last price; filter with `query`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bybit%2Ftradfi-tickers#inspect) |

## Quick start

[Preview `bybit/derivatives-symbols` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=bybit%2Fderivatives-symbols) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bybit/derivatives-symbols"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
