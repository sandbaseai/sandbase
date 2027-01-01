# Goldin API: 6 endpoints with pricing and code examples

Call 6 Goldin endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`goldin/get-auction`](../models/goldin/get-auction.md) | With a pasted auction URL or a slug from list_auctions; then search_lots(auction_id=...) for the lots. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=goldin%2Fget-auction#inspect) |
| [`goldin/get-bid-history`](../models/goldin/get-bid-history.md) | After search_lots or get_lot, with the lot_id, to see how a price was reached. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=goldin%2Fget-bid-history#inspect) |
| [`goldin/get-lot`](../models/goldin/get-lot.md) | After search_lots, or with a pasted goldin.co/item/... | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=goldin%2Fget-lot#inspect) |
| [`goldin/list-auctions`](../models/goldin/list-auctions.md) | To find an auction_id or auction_slug, then search_lots(auction_id=...) for its lots. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=goldin%2Flist-auctions#inspect) |
| [`goldin/search-lots`](../models/goldin/search-lots.md) | Start here to find lots and their identifiers (lot_id, meta_slug, auction_id). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=goldin%2Fsearch-lots#inspect) |
| [`goldin/suggest`](../models/goldin/suggest.md) | To expand or correct a keyword before search_lots. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=goldin%2Fsuggest#inspect) |

## Quick start

[Preview `goldin/get-auction` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=goldin%2Fget-auction) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "goldin/get-auction", "auction_slug": "weekly-auction-dec-2-dec-11nymoa"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
