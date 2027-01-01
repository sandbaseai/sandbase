# Flipp API: 3 endpoints with pricing and code examples

Call 3 Flipp endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`flipp/get-flyer`](../models/flipp/get-flyer.md) | Reading a retailer's weekly ad item by item. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=flipp%2Fget-flyer#inspect) |
| [`flipp/list-flyers`](../models/flipp/list-flyers.md) | Finding which retailers post a weekly ad near a location, or a flyer id for get_flyer. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=flipp%2Flist-flyers#inspect) |
| [`flipp/search-deals`](../models/flipp/search-deals.md) | Comparing who has an item on sale this week near a location, or finding coupons for a brand. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=flipp%2Fsearch-deals#inspect) |

## Quick start

[Preview `flipp/get-flyer` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=flipp%2Fget-flyer) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "flipp/get-flyer", "limit": 20, "merchant": "Ollie'"'"'s Bargain Outlet", "postal_code": "10001"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
