# Cars & Bids API: 6 endpoints with pricing and code examples

Call 6 Cars & Bids endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`carsandbids/auction`](../models/carsandbids/auction.md) | Full detail for an auction id from `search_auctions`, a sitemap or a pasted https://carsandbids.com/auctions/{id}/{slug} URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=carsandbids%2Fauction#inspect) |
| [`carsandbids/auction-comments`](../models/carsandbids/auction-comments.md) | Bid history (`filter: bids`) or the discussion for an auction id from `search_auctions` or `auction`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=carsandbids%2Fauction-comments#inspect) |
| [`carsandbids/search-auctions`](../models/carsandbids/search-auctions.md) | Find auctions or past results; take `auctions[].id` into `auction` and `auction_comments`, `seller_username` into `user_profile`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=carsandbids%2Fsearch-auctions#inspect) |
| [`carsandbids/similar-auctions`](../models/carsandbids/similar-auctions.md) | Comparable listings and recent results for an auction id. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=carsandbids%2Fsimilar-auctions#inspect) |
| [`carsandbids/suggest`](../models/carsandbids/suggest.md) | Resolve a loose car name to the search phrases the site itself proposes before calling `search_auctions`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=carsandbids%2Fsuggest#inspect) |
| [`carsandbids/user-profile`](../models/carsandbids/user-profile.md) | Seller or bidder background for a `seller_username` from `search_auctions` / `auction` or a `username` from `auction_comments`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=carsandbids%2Fuser-profile#inspect) |

## Quick start

[Preview `carsandbids/auction` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=carsandbids%2Fauction) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "carsandbids/auction", "auction_id": "rx1EZbVO"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
