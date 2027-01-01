# Auction.com API: 5 endpoints with pricing and code examples

Call 5 Auction.com endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`auction/get-auction-status`](../models/auction/get-auction-status.md) | Refreshing bid state for listings already known, or checking many listings cheaply. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=auction%2Fget-auction-status#inspect) |
| [`auction/get-listing`](../models/auction/get-listing.md) | Full detail for a listing found through search_listings or a pasted auction.com/details URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=auction%2Fget-listing#inspect) |
| [`auction/get-valuation`](../models/auction/get-valuation.md) | Pricing context for a listing (AVM, comps, last sale prices, assessed and tax values). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=auction%2Fget-valuation#inspect) |
| [`auction/search-listings`](../models/auction/search-listings.md) | Finding auction properties in an area; listing sold (closed) auctions with winning bids; locating a listing_id for get_listing,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=auction%2Fsearch-listings#inspect) |
| [`auction/suggest-locations`](../models/auction/suggest-locations.md) | Resolving a user's place name to the state/city/county/ZIP values search_listings expects, or finding the listing behind a street address. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=auction%2Fsuggest-locations#inspect) |

## Quick start

[Preview `auction/get-auction-status` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=auction%2Fget-auction-status) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "auction/get-auction-status", "listing_ids": ["2204557", "2202392"]}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
