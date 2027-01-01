# GeckoTerminal API: 11 endpoints with pricing and code examples

Call 11 GeckoTerminal endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`geckoterminal/list-dexes`](../models/geckoterminal/list-dexes.md) | Discover dex ids such as `raydium`, `orca`, `uniswap_v3` for `list_pools` kind=top. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=geckoterminal%2Flist-dexes#inspect) |
| [`geckoterminal/list-networks`](../models/geckoterminal/list-networks.md) | List all blockchain networks tracked by GeckoTerminal, including network slugs and CoinGecko platform IDs, by querying an optional page… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=geckoterminal%2Flist-networks#inspect) |
| [`geckoterminal/list-pools`](../models/geckoterminal/list-pools.md) | Market overview: what is hot, what is new, what is biggest on a chain or dex. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=geckoterminal%2Flist-pools#inspect) |
| [`geckoterminal/pool`](../models/geckoterminal/pool.md) | Detail for a pool address from `search_pools`, `token`, `token_pools` or `list_pools`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=geckoterminal%2Fpool#inspect) |
| [`geckoterminal/pool-ohlcv`](../models/geckoterminal/pool-ohlcv.md) | Pull historical OHLCV candlestick data for DEX pools using network, pool address, and timeframe. Return candles denominated in USD or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=geckoterminal%2Fpool-ohlcv#inspect) |
| [`geckoterminal/pool-trades`](../models/geckoterminal/pool-trades.md) | Recent order flow of a pool: whales (`min_volume_usd`), buy/sell pressure, last-trade prices. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=geckoterminal%2Fpool-trades#inspect) |
| [`geckoterminal/search-pools`](../models/geckoterminal/search-pools.md) | Start here to resolve a ticker like `USELESS` or a token address to pool addresses for `pool`, `pool_ohlcv` and `pool_trades`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=geckoterminal%2Fsearch-pools#inspect) |
| [`geckoterminal/token`](../models/geckoterminal/token.md) | Token-level market data and the pools to chart or trade it; the first top pool is usually the one to pass to `pool_ohlcv`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=geckoterminal%2Ftoken#inspect) |
| [`geckoterminal/token-info`](../models/geckoterminal/token-info.md) | Due diligence on a token: socials, trust score, holder concentration, authorities. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=geckoterminal%2Ftoken-info#inspect) |
| [`geckoterminal/token-pools`](../models/geckoterminal/token-pools.md) | Find every venue for a token and pick the most liquid pool for `pool_ohlcv` / `pool_trades`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=geckoterminal%2Ftoken-pools#inspect) |
| [`geckoterminal/token-prices`](../models/geckoterminal/token-prices.md) | Cheap batch price check; one call for a whole watchlist on one network. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=geckoterminal%2Ftoken-prices#inspect) |

## Quick start

[Preview `geckoterminal/list-dexes` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=geckoterminal%2Flist-dexes) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "geckoterminal/list-dexes", "network": "solana"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
