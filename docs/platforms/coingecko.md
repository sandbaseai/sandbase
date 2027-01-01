# CoinGecko API: 22 endpoints with pricing and code examples

Call 22 CoinGecko endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search CoinGecko in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22CoinGecko%22) · Add keywords or filter by type and price. No API key required.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`coingecko/api-volume-chart`](../models/coingecko/api-volume-chart.md) | Get the historical volume chart data with time in UNIX and trading volume data in BTC based on exchange's ID | [$0.008 per call](https://sandbaseai.github.io/cli/?model=coingecko%2Fapi-volume-chart#inspect) |
| [`coingecko/coins`](../models/coingecko/coins.md) | Get all the metadata (image, websites, socials, description, contract address, etc.) and market data (price, ATH, exchange tickers, etc.)… | [$0.008 per call](https://sandbaseai.github.io/cli/?model=coingecko%2Fcoins#inspect) |
| [`coingecko/coins-categories`](../models/coingecko/coins-categories.md) | Get all the coins categories with market data (market cap, volume, ...) on CoinGecko | [$0.008 per call](https://sandbaseai.github.io/cli/?model=coingecko%2Fcoins-categories#inspect) |
| [`coingecko/coins-categories-list`](../models/coingecko/coins-categories-list.md) | Coins Categories List (ID Map) from CoinGecko. Returns the official CoinGecko API response unchanged. | [$0.008 per call](https://sandbaseai.github.io/cli/?model=coingecko%2Fcoins-categories-list#inspect) |
| [`coingecko/coins-contract`](../models/coingecko/coins-contract.md) | Get all the metadata (image, websites, socials, description, contract address, etc.) and market data (price, ATH, exchange tickers, etc.)… | [$0.008 per call](https://sandbaseai.github.io/cli/?model=coingecko%2Fcoins-contract#inspect) |
| [`coingecko/coins-contract-market-chart`](../models/coingecko/coins-contract-market-chart.md) | Get the historical chart data including time in UNIX, price, market cap and 24hr volume based on asset platform and particular token… | [$0.008 per call](https://sandbaseai.github.io/cli/?model=coingecko%2Fcoins-contract-market-chart#inspect) |
| [`coingecko/coins-contract-market-chart-range`](../models/coingecko/coins-contract-market-chart-range.md) | Get the historical chart data within certain time range in UNIX along with price, market cap and 24hr volume based on asset platform and… | [$0.008 per call](https://sandbaseai.github.io/cli/?model=coingecko%2Fcoins-contract-market-chart-range#inspect) |
| [`coingecko/coins-history`](../models/coingecko/coins-history.md) | Get the historical data (price, market cap, 24hrs volume, ...) at a given date for a coin based on a particular coin ID | [$0.008 per call](https://sandbaseai.github.io/cli/?model=coingecko%2Fcoins-history#inspect) |
| [`coingecko/coins-list`](../models/coingecko/coins-list.md) | Get all the supported coins on CoinGecko with coins ID, name and symbol | [$0.008 per call](https://sandbaseai.github.io/cli/?model=coingecko%2Fcoins-list#inspect) |
| [`coingecko/coins-market-chart`](../models/coingecko/coins-market-chart.md) | Get the historical chart data of a coin including time in UNIX, price, market cap and 24hr volume based on particular coin ID | [$0.008 per call](https://sandbaseai.github.io/cli/?model=coingecko%2Fcoins-market-chart#inspect) |
| [`coingecko/coins-market-chart-range`](../models/coingecko/coins-market-chart-range.md) | Get the historical chart data of a coin within certain time range in UNIX along with price, market cap and 24hr volume based on particular… | [$0.008 per call](https://sandbaseai.github.io/cli/?model=coingecko%2Fcoins-market-chart-range#inspect) |
| [`coingecko/coins-markets`](../models/coingecko/coins-markets.md) | Get all the supported coins with price, market cap, volume and market related data | [$0.008 per call](https://sandbaseai.github.io/cli/?model=coingecko%2Fcoins-markets#inspect) |
| [`coingecko/coins-ohlc`](../models/coingecko/coins-ohlc.md) | Get the OHLC chart (Open, High, Low, Close) of a coin based on particular coin ID | [$0.008 per call](https://sandbaseai.github.io/cli/?model=coingecko%2Fcoins-ohlc#inspect) |
| [`coingecko/coins-tickers`](../models/coingecko/coins-tickers.md) | Get the coin tickers on both centralized exchange (CEX) and decentralized exchange (DEX) based on a particular coin ID | [$0.008 per call](https://sandbaseai.github.io/cli/?model=coingecko%2Fcoins-tickers#inspect) |
| [`coingecko/exchanges`](../models/coingecko/exchanges.md) | Get all the supported exchanges with exchanges' data (ID, name, country, ...) that have active trading volumes on CoinGecko | [$0.008 per call](https://sandbaseai.github.io/cli/?model=coingecko%2Fexchanges#inspect) |
| [`coingecko/exchanges-by-id`](../models/coingecko/exchanges-by-id.md) | Get exchange's data (name, year established, country, ...), exchange volume in BTC and top 100 tickers based on exchange's ID | [$0.008 per call](https://sandbaseai.github.io/cli/?model=coingecko%2Fexchanges-by-id#inspect) |
| [`coingecko/exchanges-list`](../models/coingecko/exchanges-list.md) | Exchanges List (ID Map) from CoinGecko. Returns the official CoinGecko API response unchanged. | [$0.008 per call](https://sandbaseai.github.io/cli/?model=coingecko%2Fexchanges-list#inspect) |
| [`coingecko/exchanges-tickers`](../models/coingecko/exchanges-tickers.md) | Exchange Tickers by ID from CoinGecko. Returns the official CoinGecko API response unchanged. | [$0.008 per call](https://sandbaseai.github.io/cli/?model=coingecko%2Fexchanges-tickers#inspect) |
| [`coingecko/search-trending`](../models/coingecko/search-trending.md) | This endpoint allows you query trending search coins, NFTs and categories on CoinGecko in the last 24 hours | [$0.008 per call](https://sandbaseai.github.io/cli/?model=coingecko%2Fsearch-trending#inspect) |
| [`coingecko/simple-price`](../models/coingecko/simple-price.md) | Get the prices of one or more coins by using their unique Coin API IDs, symbols, or names | [$0.008 per call](https://sandbaseai.github.io/cli/?model=coingecko%2Fsimple-price#inspect) |
| [`coingecko/simple-supported-vs-currencies`](../models/coingecko/simple-supported-vs-currencies.md) | Supported Currencies List from CoinGecko. Returns the official CoinGecko API response unchanged. | [$0.008 per call](https://sandbaseai.github.io/cli/?model=coingecko%2Fsimple-supported-vs-currencies#inspect) |
| [`coingecko/simple-token-price`](../models/coingecko/simple-token-price.md) | Get one or more token prices using their token contract addresses | [$0.008 per call](https://sandbaseai.github.io/cli/?model=coingecko%2Fsimple-token-price#inspect) |

## Quick start

[Preview `coingecko/api-volume-chart` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=coingecko%2Fapi-volume-chart) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "coingecko/api-volume-chart", "id": "binance", "days": "1"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
