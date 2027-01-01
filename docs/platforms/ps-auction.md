# PS Auction API: 6 endpoints with pricing and code examples

Call 6 PS Auction endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`psauction-se/get-filters`](../models/psauction-se/get-filters.md) | Before search_items, to turn a category name or a town into the item_type_ids or location slug the search takes, or to see how many lots… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=psauction-se%2Fget-filters#inspect) |
| [`psauction-se/get-item`](../models/psauction-se/get-item.md) | After search_items or list_auction_items returned an item_number, or when given a https://psauction.se/item/view/{number}/{slug} URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=psauction-se%2Fget-item#inspect) |
| [`psauction-se/list-auction-items`](../models/psauction-se/list-auction-items.md) | Walking a whole auction from list_auctions, or reading an auction's closed results. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=psauction-se%2Flist-auction-items#inspect) |
| [`psauction-se/list-auctions`](../models/psauction-se/list-auctions.md) | Discovering which auctions (bankruptcy estates, divestments, surplus sales) are open or recently closed on psauction.se before drilling… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=psauction-se%2Flist-auctions#inspect) |
| [`psauction-se/search-items`](../models/psauction-se/search-items.md) | Search auction lots and metadata from PS Auction using text queries, category IDs, location slugs, reserve status, and auction type filters. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=psauction-se%2Fsearch-items#inspect) |
| [`psauction-se/suggest`](../models/psauction-se/suggest.md) | Turning a vague or misspelled product word into better search_items queries and categories, or a quick 'what is on offer for X' glance. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=psauction-se%2Fsuggest#inspect) |

## Quick start

[Preview `psauction-se/get-filters` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=psauction-se%2Fget-filters) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "psauction-se/get-filters"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
