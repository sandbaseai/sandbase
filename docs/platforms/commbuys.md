# COMMBUYS API: 4 endpoints with pricing and code examples

Call 4 COMMBUYS endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`commbuys/get-bid`](../models/commbuys/get-bid.md) | After search_bids or list_open_bids, to read a solicitation in full or to get its attachment download URLs. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=commbuys%2Fget-bid#inspect) |
| [`commbuys/get-blanket`](../models/commbuys/get-blanket.md) | After search_bids returns a `blanket_number`, or with a statewide contract number such as `C14597-vCurrent`, to read the awarded… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=commbuys%2Fget-blanket#inspect) |
| [`commbuys/list-open-bids`](../models/commbuys/list-open-bids.md) | Enumerate everything currently open for responses without choosing a filter; follow `next_cursor` for later pages and pass a row's… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=commbuys%2Flist-open-bids#inspect) |
| [`commbuys/search-bids`](../models/commbuys/search-bids.md) | Find solicitations by keyword (description; with `match: any` also item description, bid number and alternate id), organization (agency),… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=commbuys%2Fsearch-bids#inspect) |

## Quick start

[Preview `commbuys/get-bid` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=commbuys%2Fget-bid) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "commbuys/get-bid", "bid_number": "BD-27-1030-0H100-0H002-136500"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
