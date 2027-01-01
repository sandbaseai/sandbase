# Vinted listings API: 2 endpoints with pricing and code examples

Call 2 Vinted listings endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`vinted/item`](../models/vinted/item.md) | You have a Vinted /items/ URL or an id from search. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=vinted%2Fitem#inspect) |
| [`vinted/search`](../models/vinted/search.md) | Start here to find Vinted listings or compare asking prices on one country site. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=vinted%2Fsearch#inspect) |

## Quick start

[Preview `vinted/item` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=vinted%2Fitem) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vinted/item", "domain": "vinted.at", "item_id": "11340260091"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
