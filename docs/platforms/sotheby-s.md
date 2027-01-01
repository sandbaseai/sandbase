# Sotheby's API: 5 endpoints with pricing and code examples

Call 5 Sotheby's endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`sothebys/auction`](../models/sothebys/auction.md) | Use after search (an Auction hit's id, or a Lot hit's auction URL) or when the user pastes… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sothebys%2Fauction#inspect) |
| [`sothebys/auction-lots`](../models/sothebys/auction-lots.md) | Use with an auction_id from auction or from a search Auction hit to list what is or was offered and what it fetched. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sothebys%2Fauction-lots#inspect) |
| [`sothebys/buy-now-item`](../models/sothebys/buy-now-item.md) | Use when a search hit has type Buy Now (its url is https://www.sothebys.com/en/buy/_{slug}) or when the user pastes such a URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sothebys%2Fbuy-now-item#inspect) |
| [`sothebys/lot`](../models/sothebys/lot.md) | Use with a lot_id from auction_lots or a search Lot hit's id, or when the user pastes… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sothebys%2Flot#inspect) |
| [`sothebys/search`](../models/sothebys/search.md) | Start here for any free-text question (artist, title, sale number, auction name). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sothebys%2Fsearch#inspect) |

## Quick start

[Preview `sothebys/auction` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=sothebys%2Fauction) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sothebys/auction", "auction_id": "68744939-7fe5-4007-8eaf-e0e16c505130"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
