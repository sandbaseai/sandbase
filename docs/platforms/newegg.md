# Newegg API: 4 endpoints with pricing and code examples

Call 4 Newegg endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`newegg/open-box`](../models/newegg/open-box.md) | Open-box availability on Newegg US for a model number or product keywords: the retailer's Open Box facet, only listings flagged open-box,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=newegg%2Fopen-box#inspect) |
| [`newegg/product`](../models/newegg/product.md) | Live price and stock for one Newegg US item number (N82E16814932771, 14-932-771, open-box variant 14-932-771R, or marketplace… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=newegg%2Fproduct#inspect) |
| [`newegg/reviews`](../models/newegg/reviews.md) | Every written customer review for a Newegg US item, 100 per page: rating, title, text, pros, cons, public display name, ISO submission… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=newegg%2Freviews#inspect) |
| [`newegg/search`](../models/newegg/search.md) | Search Newegg US by model number, SKU-like keyword or product name. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=newegg%2Fsearch#inspect) |

## Quick start

[Preview `newegg/open-box` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=newegg%2Fopen-box) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "newegg/open-box", "query": "rtx 5070"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
