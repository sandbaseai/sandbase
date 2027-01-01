# Mercari Japan API: 5 endpoints with pricing and code examples

Call 5 Mercari Japan endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`jp-mercari/item`](../models/jp-mercari/item.md) | A pasted jp.mercari.com item or Mercari Shops product URL, or an item id, when price, condition, sold state, seller or photos are needed. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=jp-mercari%2Fitem#inspect) |
| [`jp-mercari/search`](../models/jp-mercari/search.md) | Discovery and price research on Mercari Japan, including sold listings for realised prices. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=jp-mercari%2Fsearch#inspect) |
| [`jp-mercari/seller`](../models/jp-mercari/seller.md) | Vet the seller behind a listing (seller_id from `search` or `item.seller.id`). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=jp-mercari%2Fseller#inspect) |
| [`jp-mercari/seller-items`](../models/jp-mercari/seller-items.md) | What one seller offers now or has sold. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=jp-mercari%2Fseller-items#inspect) |
| [`jp-mercari/suggest`](../models/jp-mercari/suggest.md) | Turn a partial or vague product name into the keywords and category ids the site itself proposes, before `search`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=jp-mercari%2Fsuggest#inspect) |

## Quick start

[Preview `jp-mercari/item` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=jp-mercari%2Fitem) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "jp-mercari/item", "item_id": "m99246164444"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
