# Publicpurchase.com API: 4 endpoints with pricing and code examples

Call 4 Publicpurchase.com endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`publicpurchase/get-agency`](../models/publicpurchase/get-agency.md) | Resolve an agency id (or a pasted agency page URL) to the agency's identity and links. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=publicpurchase%2Fget-agency#inspect) |
| [`publicpurchase/list-agencies`](../models/publicpurchase/list-agencies.md) | Find an agency's `agency_id` for `list_agency_open_bids` or `get_agency`, or enumerate the agencies of a state or province. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=publicpurchase%2Flist-agencies#inspect) |
| [`publicpurchase/list-agency-open-bids`](../models/publicpurchase/list-agency-open-bids.md) | Get the currently open solicitations of one agency found through `list_agencies`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=publicpurchase%2Flist-agency-open-bids#inspect) |
| [`publicpurchase/list-regions`](../models/publicpurchase/list-regions.md) | Start here when you need the exact region codes; otherwise pass a known state or province code straight to `list_agencies`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=publicpurchase%2Flist-regions#inspect) |

## Quick start

[Preview `publicpurchase/get-agency` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=publicpurchase%2Fget-agency) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "publicpurchase/get-agency", "agency_id": "asotinco,wa"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
