# GMGN API: 13 endpoints with pricing and code examples

Call 13 GMGN endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`gmgn/community-messages`](../models/gmgn/community-messages.md) | Sentiment and chatter around a token. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gmgn%2Fcommunity-messages#inspect) |
| [`gmgn/dev-created-tokens`](../models/gmgn/dev-created-tokens.md) | Developer history: what else a token's creator (token_detail.creator_address) has launched. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gmgn%2Fdev-created-tokens#inspect) |
| [`gmgn/new-pairs`](../models/gmgn/new-pairs.md) | Discover tokens launched in the last minutes or hours. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gmgn%2Fnew-pairs#inspect) |
| [`gmgn/search`](../models/gmgn/search.md) | Find a token's address from its name or ticker before calling token_detail, token_trades or token_holders; or find tracked wallets by… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gmgn%2Fsearch#inspect) |
| [`gmgn/token-candles`](../models/gmgn/token-candles.md) | Price or market-cap history of a token at 1s to 1d resolution. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gmgn%2Ftoken-candles#inspect) |
| [`gmgn/token-detail`](../models/gmgn/token-detail.md) | Details for a token address from search, trending_tokens or new_pairs, or a pasted gmgn.ai token page URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gmgn%2Ftoken-detail#inspect) |
| [`gmgn/token-holders`](../models/gmgn/token-holders.md) | Holder concentration and who holds a token. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gmgn%2Ftoken-holders#inspect) |
| [`gmgn/token-traders`](../models/gmgn/token-traders.md) | Who made (or lost) the most on a token. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gmgn%2Ftoken-traders#inspect) |
| [`gmgn/token-trades`](../models/gmgn/token-trades.md) | Trading activity and signals for a token: who is buying and selling, in what size. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gmgn%2Ftoken-trades#inspect) |
| [`gmgn/top-buyers`](../models/gmgn/top-buyers.md) | Sniper/early-buyer analysis for a token. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gmgn%2Ftop-buyers#inspect) |
| [`gmgn/trending-tokens`](../models/gmgn/trending-tokens.md) | Token discovery: what is trading most right now on sol, bsc, base, eth, monad or tron. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gmgn%2Ftrending-tokens#inspect) |
| [`gmgn/wallet-profile`](../models/gmgn/wallet-profile.md) | Profile a wallet from wallet_rank, token_holders, token_trades or a gmgn.ai address URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gmgn%2Fwallet-profile#inspect) |
| [`gmgn/wallet-rank`](../models/gmgn/wallet-rank.md) | Find top-performing wallets to inspect with wallet_profile or dev_created_tokens. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gmgn%2Fwallet-rank#inspect) |

## Quick start

[Preview `gmgn/community-messages` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=gmgn%2Fcommunity-messages) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "gmgn/community-messages", "address_param": "9BB6NFEcjBCtnNLFko2FqVQBq8HHM13kCyYcdQbgpump"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
