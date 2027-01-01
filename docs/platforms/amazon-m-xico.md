# Amazon México API: 7 endpoints with pricing and code examples

Call 7 Amazon México endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`amazon-com-mx/best-sellers`](../models/amazon-com-mx/best-sellers.md) | Discover top-selling ASINs in a category, then call product, offers or prices. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-com-mx%2Fbest-sellers#inspect) |
| [`amazon-com-mx/offers`](../models/amazon-com-mx/offers.md) | Compare sellers and conditions for a known ASIN; product only returns the featured offer. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-com-mx%2Foffers#inspect) |
| [`amazon-com-mx/prices`](../models/amazon-com-mx/prices.md) | Monitor prices or stock for several known ASINs; use product for the full offer. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-com-mx%2Fprices#inspect) |
| [`amazon-com-mx/product`](../models/amazon-com-mx/product.md) | Read one product in depth after search or best_sellers. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-com-mx%2Fproduct#inspect) |
| [`amazon-com-mx/search`](../models/amazon-com-mx/search.md) | Start here to find ASINs for product, offers or prices; use node (from a category URL's node= or a best-seller rank link) for category… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-com-mx%2Fsearch#inspect) |
| [`amazon-com-mx/seller`](../models/amazon-com-mx/seller.md) | Look up a seller_id returned by offers or product. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-com-mx%2Fseller#inspect) |
| [`amazon-com-mx/suggestions`](../models/amazon-com-mx/suggestions.md) | Expand or correct a query before search. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-com-mx%2Fsuggestions#inspect) |

## Quick start

[Preview `amazon-com-mx/best-sellers` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=amazon-com-mx%2Fbest-sellers) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amazon-com-mx/best-sellers", "category": "kitchen"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
