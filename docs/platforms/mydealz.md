# mydealz API: 4 endpoints with pricing and code examples

Call 4 mydealz endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`mydealz-de/get-deal`](../models/mydealz-de/get-deal.md) | After list_deals or search_deals, or when the user pastes a mydealz deal URL, to read the description, check the code or whether it expired. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=mydealz-de%2Fget-deal#inspect) |
| [`mydealz-de/list-deals`](../models/mydealz-de/list-deals.md) | Start here for current German deals or deals in a category. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=mydealz-de%2Flist-deals#inspect) |
| [`mydealz-de/merchant-vouchers`](../models/mydealz-de/merchant-vouchers.md) | For German Gutscheincodes, Rabattcodes or promo codes at one store (amazon-de, otto-de, zalando-de, wolt.com). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=mydealz-de%2Fmerchant-vouchers#inspect) |
| [`mydealz-de/search-deals`](../models/mydealz-de/search-deals.md) | Search mydealz deal threads by keyword or merchant ID. Get paginated deal objects with pricing, voting temperature, and match counts. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=mydealz-de%2Fsearch-deals#inspect) |

## Quick start

[Preview `mydealz-de/get-deal` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=mydealz-de%2Fget-deal) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mydealz-de/get-deal", "deal_id": "2903022"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
