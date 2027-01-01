# GOV.UK API: 5 endpoints with pricing and code examples

Call 5 GOV.UK endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`gov-uk/get-manual`](../models/gov-uk/get-manual.md) | To browse an HMRC internal manual or a guidance manual's contents, find the section to read with get_page, or see what changed in a manual… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gov-uk%2Fget-manual#inspect) |
| [`gov-uk/get-page`](../models/gov-uk/get-page.md) | To read an official GOV.UK page verbatim with its dates and documents: a publication or consultation and its PDFs, a collection's document… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gov-uk%2Fget-page#inspect) |
| [`gov-uk/list-organisations`](../models/gov-uk/list-organisations.md) | To find an organisation's slug for search's organisation filter, or to see which body superseded a closed one. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gov-uk%2Flist-organisations#inspect) |
| [`gov-uk/list-product-safety-alerts`](../models/gov-uk/list-product-safety-alerts.md) | Find UK product safety alerts, reports, and recalls filtered by keyword, product category, risk level, alert type, and date range. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gov-uk%2Flist-product-safety-alerts#inspect) |
| [`gov-uk/search`](../models/gov-uk/search.md) | Search GOV.UK documents, consultations, and guidance by keyword, department, or date range. Retrieve document titles, paths, formats, and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gov-uk%2Fsearch#inspect) |

## Quick start

[Preview `gov-uk/get-manual` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=gov-uk%2Fget-manual) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "gov-uk/get-manual", "path": "/hmrc-internal-manuals/inheritance-tax-manual"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
