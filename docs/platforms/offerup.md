# OfferUp API: 6 endpoints with pricing and code examples

Call 6 OfferUp endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`offerup/categories`](../models/offerup/categories.md) | Pull OfferUp category taxonomy nodes with IDs, display labels, and paths. Filter by parent ID, toggle level-3 subcategories, or target by… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=offerup%2Fcategories#inspect) |
| [`offerup/listing`](../models/offerup/listing.md) | Verify that a listing found by `search_listings` is still available (`available` is true only while the state is LISTED and the listing is… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=offerup%2Flisting#inspect) |
| [`offerup/search-listings`](../models/offerup/search-listings.md) | Find local used items: pass the query, the coordinates of the place to search around and optional filters; take listing_id into `listing`… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=offerup%2Fsearch-listings#inspect) |
| [`offerup/seller`](../models/offerup/seller.md) | Assess the seller behind a listing (`seller.user_id` from `listing`) before contacting them; use `seller_listings` for what they currently… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=offerup%2Fseller#inspect) |
| [`offerup/seller-listings`](../models/offerup/seller-listings.md) | See everything a seller found through `listing` or `seller` currently offers; pass `continuation` back to page. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=offerup%2Fseller-listings#inspect) |
| [`offerup/suggest`](../models/offerup/suggest.md) | Turn a partial or ambiguous phrase into the search terms OfferUp itself proposes before calling `search_listings`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=offerup%2Fsuggest#inspect) |

## Quick start

[Preview `offerup/categories` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=offerup%2Fcategories) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "offerup/categories"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
