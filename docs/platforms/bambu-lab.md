# Bambu Lab API: 5 endpoints with pricing and code examples

Call 5 Bambu Lab endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`bambulab/list-products`](../models/bambulab/list-products.md) | Finding the handle that product needs, or listing what a store carries. | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=bambulab%2Flist-products#inspect) |
| [`bambulab/printer-specs`](../models/bambulab/printer-specs.md) | Checking or comparing printer specifications; call once per printer. | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=bambulab%2Fprinter-specs#inspect) |
| [`bambulab/product`](../models/bambulab/product.md) | Checking the official price, stock, colours or bundle contents of a printer, filament or part. | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=bambulab%2Fproduct#inspect) |
| [`bambulab/search-wiki`](../models/bambulab/search-wiki.md) | Finding the official guide for a task, part, error code or printer. | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=bambulab%2Fsearch-wiki#inspect) |
| [`bambulab/wiki-page`](../models/bambulab/wiki-page.md) | Reading a guide found with search_wiki or pasted as a wiki.bambulab.com link. | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=bambulab%2Fwiki-page#inspect) |

## Quick start

[Preview `bambulab/list-products` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=bambulab%2Flist-products) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bambulab/list-products", "store": "us"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
