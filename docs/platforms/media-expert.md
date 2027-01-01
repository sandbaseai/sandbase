# Media Expert API: 2 endpoints with pricing and code examples

Call 2 Media Expert endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`mediaexpert-pl/category`](../models/mediaexpert-pl/category.md) | Browse or monitor prices across a mediaexpert.pl category (for example smartphones or TVs) page by page, then pass an item `url` to… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=mediaexpert-pl%2Fcategory#inspect) |
| [`mediaexpert-pl/product`](../models/mediaexpert-pl/product.md) | Price, availability and specs for a mediaexpert.pl product URL, pasted or taken from `category` items. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=mediaexpert-pl%2Fproduct#inspect) |

## Quick start

[Preview `mediaexpert-pl/category` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=mediaexpert-pl%2Fcategory) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mediaexpert-pl/category", "url": "https://www.mediaexpert.pl/smartfony-i-zegarki/smartfony"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
