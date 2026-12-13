# Shopify Catalog Lookup Catalog API: pricing, parameters and code examples

`shopify/catalog-lookup-catalog` · data API · Shopify · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Look up 1–50 products using product_ids returned by search, or product URLs.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "shopify/catalog-lookup-catalog", "product_ids": ["[]"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('shopify/catalog-lookup-catalog', {'product_ids': ['[]']})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("shopify/catalog-lookup-catalog", {
  "product_ids": [
    "[]"
  ]
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "shopify/catalog-lookup-catalog", sandbase.Params{
	"product_ids": []any{"[]"},
})
```

Same call via the path form: `POST /v1/api/shopify/catalog-lookup-catalog` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `view` | string |  | Advanced Shopify output view. Leave empty for the default representation.  |
| `intent` | string |  | Optional shopping preferences or intended use.  |
| `region` | string |  | Buyer's state, province or region, such as CA.  |
| `country` | string |  | Buyer's two-letter country code, such as US, CA or GB, for localized results.  |
| `filters` | object |  | Advanced filters, such as {"available":true,"price":{"max":15000}}. Price amounts use minor currency units: 15000 means USD 150.  |
| `currency` | string |  | Three-letter currency code, such as USD, CAD or GBP.  |
| `language` | string |  | Preferred language tag, such as en or en-US.  |
| `postal_code` | string |  | Buyer's postal or ZIP code for localized results.  |
| `product_ids` | array | yes | Paste 1–50 product IDs from search or product URLs. In the web form, separate entries with commas.  |

## Details

Product records, product metadata and optional messages. Search includes pagination.cursor/has_next_page; repeat the original query with the returned cursor.

### When to use

Look up 1–50 products using product_ids returned by search, or product URLs. Inspect messages for unmatched identifiers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/shopify/catalog-lookup-catalog" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_ids": ["[]"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `product_ids` | array<string> | Yes | Paste 1–50 product IDs from search or product URLs. In the web form, separate entries with commas. |
| `country` | string | No | Buyer's two-letter country code, such as US, CA or GB, for localized results. |
| `currency` | string | No | Three-letter currency code, such as USD, CAD or GBP. |
| `language` | string | No | Preferred language tag, such as en or en-US. |
| `region` | string | No | Buyer's state, province or region, such as CA. |
| `postal_code` | string | No | Buyer's postal or ZIP code for localized results. |
| `intent` | string | No | Optional shopping preferences or intended use. |
| `filters` | object | No | Advanced filters, such as {"available":true,"price":{"max":15000}}. Price amounts use minor currency units: 15000 means USD 150. |
| `view` | string | No | Advanced Shopify output view. Leave empty for the default representation. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "products": [
    {
      "id": "<id>",
      "title": "<title>",
      "description": {},
      "price_range": {},
      "variants": [],
      "media": [],
      "rating": {},
      "options": [],
      "metadata": {}
    }
  ]
}
```

### Notes

- Data comes from Shopify through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/shopify/catalog-lookup-catalog.json`](../../../catalog/models/shopify/catalog-lookup-catalog.json) · Store page: https://www.sandbase.ai/model/shopify/catalog-lookup-catalog
