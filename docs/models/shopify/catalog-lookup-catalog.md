# Shopify Catalog Lookup Catalog API: pricing, parameters and code examples

`shopify/catalog-lookup-catalog` · data API · Shopify · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Look up 1–50 products using product_ids returned by search, or product URLs.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

The Shopify Catalog Lookup Catalog API retrieves product records and catalog metadata for a specific set of items. It accepts between 1 and 50 product IDs or product URLs, alongside optional localization and filter criteria. If any requested items cannot be resolved, diagnostic messages are included alongside the matched products.

### Use cases

- Hydrate detailed product information for items returned from catalog search results.
- Resolve raw Shopify product URLs into structured catalog records.
- Retrieve localized product availability and pricing for specific country and currency codes.
- Check whether saved product identifiers remain active or have been removed.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "messages": [
    {
      "code": "not_found",
      "content": "[]",
      "type": "info"
    }
  ],
  "products": []
}
```

### Response fields

| Field | Meaning |
|---|---|
| `messages[]` | List of informational notices, errors, or resolution warnings regarding the lookup request. |
| `messages[].code` | Machine-readable status code describing the issue, such as not_found. |
| `messages[].content` | Identifier or string value associated with the returned status message. |
| `messages[].type` | Classification of the message severity, such as info or warning. |

### Notes

- Supply between 1 and 50 identifiers or URLs in the product_ids parameter.
- To obtain valid product identifiers, query [shopify/catalog-search-catalog](/apis/shopify/catalog-search-catalog).
- Unmatched or missing items do not fail the request; verify unreturned items using the messages array.
- Data comes from Shopify and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/shopify/catalog-lookup-catalog.json`](../../../catalog/models/shopify/catalog-lookup-catalog.json) · Store page: https://www.sandbase.ai/model/shopify/catalog-lookup-catalog
