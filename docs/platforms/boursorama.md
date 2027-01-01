# Boursorama API: 7 endpoints with pricing and code examples

Call 7 Boursorama endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`boursorama/get-bond`](../models/boursorama/get-bond.md) | Detail for a symbol returned by list_bonds, search_instruments or suggest_instruments. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=boursorama%2Fget-bond#inspect) |
| [`boursorama/get-history`](../models/boursorama/get-history.md) | Time series for a symbol from search_instruments / list_bonds. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=boursorama%2Fget-history#inspect) |
| [`boursorama/get-last-trades`](../models/boursorama/get-last-trades.md) | Recent prints for a symbol; an empty list means no trade today. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=boursorama%2Fget-last-trades#inspect) |
| [`boursorama/get-quote`](../models/boursorama/get-quote.md) | Generic detail for a symbol from search_instruments or suggest_instruments; for bonds prefer get_bond, which maps the bond characteristics… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=boursorama%2Fget-quote#inspect) |
| [`boursorama/list-bonds`](../models/boursorama/list-bonds.md) | Search European bonds by market code, maturity, category, and coupon nature. Get yield to maturity, duration, coupon rates, and pricing… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=boursorama%2Flist-bonds#inspect) |
| [`boursorama/search-instruments`](../models/boursorama/search-instruments.md) | Start here to resolve a name or ISIN to a Boursorama symbol, then call get_quote / get_bond / get_history with it. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=boursorama%2Fsearch-instruments#inspect) |
| [`boursorama/suggest-instruments`](../models/boursorama/suggest-instruments.md) | Resolve an ISIN to a symbol and learn whether BoursoBank customers can trade it. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=boursorama%2Fsuggest-instruments#inspect) |

## Quick start

[Preview `boursorama/get-bond` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=boursorama%2Fget-bond) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "boursorama/get-bond", "symbol": "1rPFRCASA010886"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
