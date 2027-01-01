# HiBid API: 6 endpoints with pricing and code examples

Call 6 HiBid endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`hibid/auction`](../models/hibid/auction.md) | After `search_auctions` or `search_lots`, or when given a hibid.com/catalog/{id} URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hibid%2Fauction#inspect) |
| [`hibid/auctioneers`](../models/hibid/auctioneers.md) | To find an auctioneer_id for `search_auctions`, or to resolve an auctioneer subdomain (its site id) to the company record. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hibid%2Fauctioneers#inspect) |
| [`hibid/lot`](../models/hibid/lot.md) | After `search_lots`, or when given a hibid.com/lot/{id} URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hibid%2Flot#inspect) |
| [`hibid/lot-bids`](../models/hibid/lot-bids.md) | To see how a lot is being bid on. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hibid%2Flot-bids#inspect) |
| [`hibid/search-auctions`](../models/hibid/search-auctions.md) | Search active and archived HiBid auctions by keyword, location, auctioneer, or date. Returns event dates, locations, lot counts, and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hibid%2Fsearch-auctions#inspect) |
| [`hibid/search-lots`](../models/hibid/search-lots.md) | Start here to find lot ids (for `lot` and `lot_bids`) and auction ids, or to list one auction's catalog (auction_id, sort LOT_NUMBER). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hibid%2Fsearch-lots#inspect) |

## Quick start

[Preview `hibid/auction` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=hibid%2Fauction) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hibid/auction", "auction_id": "805737"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
