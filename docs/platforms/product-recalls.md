# Product Recalls API: 10 endpoints with pricing and code examples

Call 10 Product Recalls endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`product-recalls/eu-recall-detail`](../models/product-recalls/eu-recall-detail.md) | Get details for an individual EU Safety Gate product recall using its alert number. It returns product identifiers, risk assessments,… | [$0.001917 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=product-recalls%2Feu-recall-detail#inspect) |
| [`product-recalls/eu-recall-stats`](../models/product-recalls/eu-recall-stats.md) | List aggregate counts of European Union Safety Gate product safety alerts grouped by category, origin, country, or risk factors. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=product-recalls%2Feu-recall-stats#inspect) |
| [`product-recalls/eu-recalls`](../models/product-recalls/eu-recalls.md) | List safety alerts for non-food consumer products from the European Safety Gate system. Filter records by product category, notifying… | [$0.004188 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=product-recalls%2Feu-recalls#inspect) |
| [`product-recalls/identifier-search`](../models/product-recalls/identifier-search.md) | Look up US, UK, and EU product safety recalls using an Amazon ASIN, UPC, EAN barcode, SKU, or model number. | [$0.002396 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=product-recalls%2Fidentifier-search#inspect) |
| [`product-recalls/recall-totals`](../models/product-recalls/recall-totals.md) | Get total notice counts, recent recall numbers, and latest record dates across US, UK, and EU safety databases without providing any inputs. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=product-recalls%2Frecall-totals#inspect) |
| [`product-recalls/search`](../models/product-recalls/search.md) | Search consumer product safety recalls across the United States, United Kingdom, and European Union using keywords or product identifiers.… | [$0.004188 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=product-recalls%2Fsearch#inspect) |
| [`product-recalls/uk-recall-detail`](../models/product-recalls/uk-recall-detail.md) | Look up detailed safety recall records for a specific UK product notice using its official report link. | [$0.001917 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=product-recalls%2Fuk-recall-detail#inspect) |
| [`product-recalls/uk-recalls`](../models/product-recalls/uk-recalls.md) | List UK product recalls, safety reports, and safety alerts from the Office for Product Safety and Standards with optional keyword,… | [$0.004188 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=product-recalls%2Fuk-recalls#inspect) |
| [`product-recalls/us-recall-detail`](../models/product-recalls/us-recall-detail.md) | Get detailed information about a United States Consumer Product Safety Commission recall using a recall number or recall ID. | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=product-recalls%2Fus-recall-detail#inspect) |
| [`product-recalls/us-recalls`](../models/product-recalls/us-recalls.md) | List US consumer product safety recalls with details on hazards, affected units, and remedies. Filter notices by keyword, manufacturer… | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=product-recalls%2Fus-recalls#inspect) |

## Quick start

[Preview `product-recalls/eu-recall-detail` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=product-recalls%2Feu-recall-detail) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "product-recalls/eu-recall-detail", "alert_number": "SR/03704/26"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
