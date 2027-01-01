# IKEA API: 8 endpoints with pricing and code examples

Call 8 IKEA endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ikea/availability`](../models/ikea/availability.md) | Per-store stock and home-delivery or click-and-collect availability of an IKEA article in any IKEA market on www.ikea.com, with store… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ikea%2Favailability#inspect) |
| [`ikea/discover`](../models/ikea/discover.md) | Discover product cards on the first page of an IKEA category in any IKEA market on www.ikea.com (/{country}/{language}/ storefronts such… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ikea%2Fdiscover#inspect) |
| [`ikea/materials-care`](../models/ikea/materials-care.md) | Read component materials and care instructions of an IKEA product in any IKEA market on www.ikea.com (/{country}/{language}/ storefronts… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ikea%2Fmaterials-care#inspect) |
| [`ikea/product`](../models/ikea/product.md) | Get one IKEA product by URL with name, price, images, dimensions, materials, rating and store stock when a store ID is given. | [$0.00015 per call](https://sandbaseai.github.io/cli/?model=ikea%2Fproduct#inspect) |
| [`ikea/reviews`](../models/ikea/reviews.md) | Read review excerpts embedded on an IKEA product page in any IKEA market on www.ikea.com (/{country}/{language}/ storefronts such as… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ikea%2Freviews#inspect) |
| [`ikea/safety-documents`](../models/ikea/safety-documents.md) | Read IKEA product safety warnings and links to assembly or care PDFs in any IKEA market on www.ikea.com (/{country}/{language}/… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ikea%2Fsafety-documents#inspect) |
| [`ikea/search`](../models/ikea/search.md) | Search IKEA's US store by keyword and get title, price, rating, and image for each product in one normalized response. | [variable (reference: $0.00085)](https://sandbaseai.github.io/cli/?model=ikea%2Fsearch#inspect) |
| [`ikea/variants`](../models/ikea/variants.md) | Read source-linked color/style alternatives of an IKEA product in any IKEA market on www.ikea.com (/{country}/{language}/ storefronts such… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ikea%2Fvariants#inspect) |

## Quick start

[Preview `ikea/availability` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ikea%2Favailability) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ikea/availability", "url": "https://www.ikea.com/us/en/p/billy-bookcase-white-20522046/"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
