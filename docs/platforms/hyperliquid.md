# Hyperliquid API: 12 endpoints with pricing and code examples

Call 12 Hyperliquid endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`hyperliquid/account`](../models/hyperliquid/account.md) | Positions and liquidation prices for a trader, sub-account or vault address (from recent_trades users, account_fills or a vault). | about $0.01 per call |
| [`hyperliquid/account-fills`](../models/hyperliquid/account-fills.md) | Trade and liquidation history for an address. | about $0.01 per call |
| [`hyperliquid/account-funding`](../models/hyperliquid/account-funding.md) | Realized funding for a trader or vault. | about $0.01 per call |
| [`hyperliquid/account-ledger`](../models/hyperliquid/account-ledger.md) | Money movements and liquidation ledger entries for an address. | about $0.01 per call |
| [`hyperliquid/candles`](../models/hyperliquid/candles.md) | Price history for a coin from markets. | about $0.01 per call |
| [`hyperliquid/exchange-stats`](../models/hyperliquid/exchange-stats.md) | A quick health and size read of the exchange; the at-cap list tells which markets cannot take new open interest right now. | about $0.01 per call |
| [`hyperliquid/funding-history`](../models/hyperliquid/funding-history.md) | Historical funding for a coin from markets. | about $0.01 per call |
| [`hyperliquid/markets`](../models/hyperliquid/markets.md) | Start here to discover coin identifiers and read live funding and open interest. | about $0.01 per call |
| [`hyperliquid/order-book`](../models/hyperliquid/order-book.md) | Current liquidity for a coin from markets. | about $0.01 per call |
| [`hyperliquid/predicted-fundings`](../models/hyperliquid/predicted-fundings.md) | Compare upcoming funding across venues or fetch the next Hyperliquid funding for all coins in one call. | about $0.01 per call |
| [`hyperliquid/recent-trades`](../models/hyperliquid/recent-trades.md) | Latest prints for a coin from markets. | about $0.01 per call |
| [`hyperliquid/vault`](../models/hyperliquid/vault.md) | Look up a vault such as HLP by its address. | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hyperliquid/account", "address_param": "0xdfc24b077bc1425ad1dea75bcb6f8158e10df303"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
