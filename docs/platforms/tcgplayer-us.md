# TCGplayer US API: 9 endpoints with pricing and code examples

Call 9 TCGplayer US endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`tcgplayer/listings`](../models/tcgplayer/listings.md) | After product or search_products, to see who sells a productId and at what price. | variable (reference: $0.01) |
| [`tcgplayer/price-history`](../models/tcgplayer/price-history.md) | Trend for a known productId. | variable (reference: $0.01) |
| [`tcgplayer/product`](../models/tcgplayer/product.md) | One known productId (from search_products, suggest, set_price_guide) or a tcgplayer.com/product/{id} URL. | variable (reference: $0.01) |
| [`tcgplayer/product-lines`](../models/tcgplayer/product-lines.md) | To find the product_line url name for search_products and suggest, or the product_line_id for sets. | variable (reference: $0.01) |
| [`tcgplayer/recent-sales`](../models/tcgplayer/recent-sales.md) | Actual transaction prices for a known productId, newest first. | variable (reference: $0.01) |
| [`tcgplayer/search-products`](../models/tcgplayer/search-products.md) | Start here to find a productId by name. | variable (reference: $0.01) |
| [`tcgplayer/set-price-guide`](../models/tcgplayer/set-price-guide.md) | Whole-set pricing for a set_id from sets or the set_id of a product. | variable (reference: $0.01) |
| [`tcgplayer/sets`](../models/tcgplayer/sets.md) | To find a set_id for set_price_guide or a set url name for search_products. | variable (reference: $0.01) |
| [`tcgplayer/suggest`](../models/tcgplayer/suggest.md) | Quick name-to-productId resolution or typeahead. | variable (reference: $0.01) |

## Quick start

[Preview `tcgplayer/listings` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=tcgplayer%2Flistings) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tcgplayer/listings", "product_id": 8055}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
