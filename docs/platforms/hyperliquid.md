# Hyperliquid API: 12 endpoints with pricing and code examples

Call 12 Hyperliquid endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`hyperliquid/account`](../models/hyperliquid/account.md) | Positions and liquidation prices for a trader, sub-account or vault address (from recent_trades users, account_fills or a vault). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hyperliquid%2Faccount#inspect) |
| [`hyperliquid/account-fills`](../models/hyperliquid/account-fills.md) | Trade and liquidation history for an address. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hyperliquid%2Faccount-fills#inspect) |
| [`hyperliquid/account-funding`](../models/hyperliquid/account-funding.md) | Realized funding for a trader or vault. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hyperliquid%2Faccount-funding#inspect) |
| [`hyperliquid/account-ledger`](../models/hyperliquid/account-ledger.md) | Money movements and liquidation ledger entries for an address. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hyperliquid%2Faccount-ledger#inspect) |
| [`hyperliquid/candles`](../models/hyperliquid/candles.md) | Price history for a coin from markets. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hyperliquid%2Fcandles#inspect) |
| [`hyperliquid/exchange-stats`](../models/hyperliquid/exchange-stats.md) | A quick health and size read of the exchange; the at-cap list tells which markets cannot take new open interest right now. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hyperliquid%2Fexchange-stats#inspect) |
| [`hyperliquid/funding-history`](../models/hyperliquid/funding-history.md) | Historical funding for a coin from markets. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hyperliquid%2Ffunding-history#inspect) |
| [`hyperliquid/markets`](../models/hyperliquid/markets.md) | Start here to discover coin identifiers and read live funding and open interest. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hyperliquid%2Fmarkets#inspect) |
| [`hyperliquid/order-book`](../models/hyperliquid/order-book.md) | Current liquidity for a coin from markets. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hyperliquid%2Forder-book#inspect) |
| [`hyperliquid/predicted-fundings`](../models/hyperliquid/predicted-fundings.md) | Compare upcoming funding across venues or fetch the next Hyperliquid funding for all coins in one call. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hyperliquid%2Fpredicted-fundings#inspect) |
| [`hyperliquid/recent-trades`](../models/hyperliquid/recent-trades.md) | Latest prints for a coin from markets. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hyperliquid%2Frecent-trades#inspect) |
| [`hyperliquid/vault`](../models/hyperliquid/vault.md) | Look up a vault such as HLP by its address. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hyperliquid%2Fvault#inspect) |

## Quick start

[Preview `hyperliquid/account` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=hyperliquid%2Faccount) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hyperliquid/account", "address_param": "0xdfc24b077bc1425ad1dea75bcb6f8158e10df303"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
