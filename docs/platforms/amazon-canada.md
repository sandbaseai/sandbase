# Amazon Canada API: 5 endpoints with pricing and code examples

Call 5 Amazon Canada endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`amazon-ca/bestsellers`](../models/amazon-ca/bestsellers.md) | Ranked popular products in a category; an unknown category slug is not_found. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-ca%2Fbestsellers#inspect) |
| [`amazon-ca/offer`](../models/amazon-ca/offer.md) | Current Canadian price, seller and availability of a known ASIN. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-ca%2Foffer#inspect) |
| [`amazon-ca/product`](../models/amazon-ca/product.md) | Full catalogue record for one ASIN. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-ca%2Fproduct#inspect) |
| [`amazon-ca/search`](../models/amazon-ca/search.md) | Find ASINs for a keyword before calling product or offer; empty results (count 0) are a legitimate answer for an unknown query. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-ca%2Fsearch#inspect) |
| [`amazon-ca/suggestions`](../models/amazon-ca/suggestions.md) | Expand a partial keyword into the phrases Amazon.ca shoppers search for. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-ca%2Fsuggestions#inspect) |

## Quick start

[Preview `amazon-ca/bestsellers` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=amazon-ca%2Fbestsellers) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amazon-ca/bestsellers", "category": "hpc"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
