# Cardmarket Trading Card Prices API: 2 endpoints with pricing and code examples

Call 2 Cardmarket Trading Card Prices endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`cardmarket/get-product`](../models/cardmarket/get-product.md) | Look up the EU market price of a specific Cardmarket idProduct, for example one found with search_products. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=cardmarket%2Fget-product#inspect) |
| [`cardmarket/search-products`](../models/cardmarket/search-products.md) | Find the Cardmarket idProduct and EU market price of a card or sealed product (Magic, Pokémon, Yu-Gi-Oh!, One Piece, Lorcana and other… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=cardmarket%2Fsearch-products#inspect) |

## Quick start

[Preview `cardmarket/get-product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=cardmarket%2Fget-product) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cardmarket/get-product", "game": "one-piece", "id_product": 690368}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
