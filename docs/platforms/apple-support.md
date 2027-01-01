# Apple Support API: 7 endpoints with pricing and code examples

Call 7 Apple Support endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`support-apple/article`](../models/support-apple/article.md) | Read the full text of a support article by numeric id (from `search`, `product_docs` or a pasted support.apple.com URL). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=support-apple%2Farticle#inspect) |
| [`support-apple/docs-products`](../models/support-apple/docs-products.md) | List Apple products, IDs, image URLs, and documentation links by category slug and locale. Group models, accessories, and operating systems. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=support-apple%2Fdocs-products#inspect) |
| [`support-apple/product-docs`](../models/support-apple/product-docs.md) | Given a docs product_id (from `docs_products`), get the tech_specs article_id and the official document links for that product. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=support-apple%2Fproduct-docs#inspect) |
| [`support-apple/repair-pricing`](../models/support-apple/repair-pricing.md) | Repair or battery/screen replacement cost for an Apple device. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=support-apple%2Frepair-pricing#inspect) |
| [`support-apple/search`](../models/support-apple/search.md) | Start here to find an article_id (numeric docid) for `article` or `tech_specs`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=support-apple%2Fsearch#inspect) |
| [`support-apple/suggest`](../models/support-apple/suggest.md) | Cheap query expansion before `search`; quick links often point straight at the relevant article or repair page. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=support-apple%2Fsuggest#inspect) |
| [`support-apple/tech-specs`](../models/support-apple/tech-specs.md) | Official specifications for one Apple product: capacity, size and weight, display, power and battery (fast-charge requirements), cellular… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=support-apple%2Ftech-specs#inspect) |

## Quick start

[Preview `support-apple/article` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=support-apple%2Farticle) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "support-apple/article", "article_id": "102574", "locale": "en-us"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
