# Mercari US listings API: 2 endpoints with pricing and code examples

Call 2 Mercari US listings endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`mercari-us/item`](../models/mercari-us/item.md) | Get pricing, seller metrics, descriptions, and shipping specifications for a single Mercari US listing using an item ID or URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=mercari-us%2Fitem#inspect) |
| [`mercari-us/search`](../models/mercari-us/search.md) | Start here to find listings, compare asking prices, or read sold prices (status sold). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=mercari-us%2Fsearch#inspect) |

## Quick start

[Preview `mercari-us/item` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=mercari-us%2Fitem) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mercari-us/item", "item_id": "m11956119761"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
