# Christie's API: 4 endpoints with pricing and code examples

Call 4 Christie's endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`christies/get-auction`](../models/christies/get-auction.md) | A known sale id (from search_lots `sale.sale_id`, get_lot `sale.sale_id`) or a christies.com/en/auction/ URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=christies%2Fget-auction#inspect) |
| [`christies/list-auction-lots`](../models/christies/list-auction-lots.md) | Full catalogue or results of a sale whose sale_id, sale_number and sale_room_code you have (get_auction returns all three). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=christies%2Flist-auction-lots#inspect) |
| [`christies/search-auctions`](../models/christies/search-auctions.md) | Find a sale by name, collection or keyword; then get_auction with the returned `url` for its header and lot count. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=christies%2Fsearch-auctions#inspect) |
| [`christies/search-lots`](../models/christies/search-lots.md) | Find lots by artist, title or keyword across all Christie's sales; refine with the `filter_groups` option ids. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=christies%2Fsearch-lots#inspect) |

## Quick start

[Preview `christies/get-auction` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=christies%2Fget-auction) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "christies/get-auction", "sale_id": "31033"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
