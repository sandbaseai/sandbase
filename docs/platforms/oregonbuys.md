# OregonBuys API: 3 endpoints with pricing and code examples

Call 3 OregonBuys endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`oregonbuys/get-bid`](../models/oregonbuys/get-bid.md) | After search_bids or list_open_bids, to read a solicitation in full or to get its attachment download URLs. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=oregonbuys%2Fget-bid#inspect) |
| [`oregonbuys/list-open-bids`](../models/oregonbuys/list-open-bids.md) | Enumerate everything currently open for responses without choosing a filter; follow `next_cursor` for later pages and pass a row's… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=oregonbuys%2Flist-open-bids#inspect) |
| [`oregonbuys/search-bids`](../models/oregonbuys/search-bids.md) | Find solicitations by keyword (description, item description, bid number, alternate id), organization, buyer, type code, status, category… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=oregonbuys%2Fsearch-bids#inspect) |

## Quick start

[Preview `oregonbuys/get-bid` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=oregonbuys%2Fget-bid) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "oregonbuys/get-bid", "bid_number": "S-Q10089-00018700"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
