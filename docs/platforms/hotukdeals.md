# hotukdeals API: 4 endpoints with pricing and code examples

Call 4 hotukdeals endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`hotukdeals/get-deal`](../models/hotukdeals/get-deal.md) | After list_deals or search_deals, or when the user pastes a hotukdeals deal URL, to read the description, check the code or whether it… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hotukdeals%2Fget-deal#inspect) |
| [`hotukdeals/list-deals`](../models/hotukdeals/list-deals.md) | Start here for current UK deals or deals in a category. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hotukdeals%2Flist-deals#inspect) |
| [`hotukdeals/merchant-vouchers`](../models/hotukdeals/merchant-vouchers.md) | For UK discount codes, promo codes or voucher codes at one store (amazon-uk, boots.com, currys.co.uk, deliveroo.co.uk). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hotukdeals%2Fmerchant-vouchers#inspect) |
| [`hotukdeals/search-deals`](../models/hotukdeals/search-deals.md) | Search hotukdeals threads using keywords or merchant IDs. Retrieve deal posts with community ratings, merchant metadata, and match counts… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hotukdeals%2Fsearch-deals#inspect) |

## Quick start

[Preview `hotukdeals/get-deal` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=hotukdeals%2Fget-deal) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hotukdeals/get-deal", "deal_id": "5076121"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
