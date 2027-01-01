# Capitol Trades API: 7 endpoints with pricing and code examples

Call 7 Capitol Trades endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`capitoltrades/get-issuer`](../models/capitoltrades/get-issuer.md) | You have an issuer_id (from search_issuers, list_issuers or a trade row) or a pasted issuer URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=capitoltrades%2Fget-issuer#inspect) |
| [`capitoltrades/get-politician`](../models/capitoltrades/get-politician.md) | You have a politician_id (from list_politicians, a trade row or a pasted politician URL) and need the profile and their trades. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=capitoltrades%2Fget-politician#inspect) |
| [`capitoltrades/get-trade`](../models/capitoltrades/get-trade.md) | You have a tx_id (from search_trades or a pasted trade URL) and need the filing details. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=capitoltrades%2Fget-trade#inspect) |
| [`capitoltrades/list-issuers`](../models/capitoltrades/list-issuers.md) | Which issuers Congress trades most, or browsing issuers by sector or market cap. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=capitoltrades%2Flist-issuers#inspect) |
| [`capitoltrades/list-politicians`](../models/capitoltrades/list-politicians.md) | Which members of Congress trade most or most recently, or finding a politician_id. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=capitoltrades%2Flist-politicians#inspect) |
| [`capitoltrades/search-issuers`](../models/capitoltrades/search-issuers.md) | You need an issuer_id for a company or ticker before filtering trades or reading the issuer. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=capitoltrades%2Fsearch-issuers#inspect) |
| [`capitoltrades/search-trades`](../models/capitoltrades/search-trades.md) | Recent US congressional stock purchases or sales, one politician's or one issuer's trades, trades by party, chamber, state, committee,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=capitoltrades%2Fsearch-trades#inspect) |

## Quick start

[Preview `capitoltrades/get-issuer` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=capitoltrades%2Fget-issuer) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "capitoltrades/get-issuer", "issuer_id": "429789"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
