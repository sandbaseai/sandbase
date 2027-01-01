# PeerSpot API: 4 endpoints with pricing and code examples

Call 4 PeerSpot endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`peerspot/compare`](../models/peerspot/compare.md) | PeerSpot head-to-head comparison of two products: category ranking, average rating (out of 10), reviews sentiment and review count per… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=peerspot%2Fcompare#inspect) |
| [`peerspot/product`](../models/peerspot/product.md) | One PeerSpot product page: average rating and review count, willingness to recommend, category ranking and mindshare, editorial… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=peerspot%2Fproduct#inspect) |
| [`peerspot/reviews`](../models/peerspot/reviews.md) | One page (10 reviews) of full-text PeerSpot reviews for a product: star rating, title, date, reviewer role and labels, company size,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=peerspot%2Freviews#inspect) |
| [`peerspot/search`](../models/peerspot/search.md) | Find PeerSpot product pages for a vendor or product name. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=peerspot%2Fsearch#inspect) |

## Quick start

[Preview `peerspot/compare` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=peerspot%2Fcompare) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "peerspot/compare", "product_a": "microsoft-teams", "product_b": "slack-business-enterprise"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
