# Shopify Storefront Lookup Catalog API: pricing, parameters and code examples

`shopify/storefront-lookup-catalog` · data API · Shopify · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Look up 1–10 product_ids within store_domain.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "shopify/storefront-lookup-catalog", "store_domain": "www.lemsshoes.com", "product_ids": ["[]"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('shopify/storefront-lookup-catalog', {'store_domain': 'www.lemsshoes.com', 'product_ids': ['[]']})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("shopify/storefront-lookup-catalog", {
  "store_domain": "www.lemsshoes.com",
  "product_ids": [
    "[]"
  ]
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "shopify/storefront-lookup-catalog", sandbase.Params{
	"store_domain": "www.lemsshoes.com",
	"product_ids": []any{"[]"},
})
```

Same call via the path form: `POST /v1/api/shopify/storefront-lookup-catalog` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `intent` | string |  | Optional shopping preferences or intended use.  |
| `region` | string |  | Buyer's state, province or region, such as CA.  |
| `country` | string |  | Buyer's two-letter country code, such as US, CA or GB, for localized results.  |
| `filters` | object |  | Advanced filters, such as {"available":true,"price":{"max":15000}}. Price amounts use minor currency units: 15000 means USD 150.  |
| `currency` | string |  | Three-letter currency code, such as USD, CAD or GBP.  |
| `language` | string |  | Preferred language tag, such as en or en-US.  |
| `postal_code` | string |  | Buyer's postal or ZIP code for localized results.  |
| `product_ids` | array | yes | Paste 1–10 product IDs from search in this store. In the web form, separate entries with commas.  |
| `store_domain` | string | yes | Store domain, such as `www.lemsshoes.com`. Enter the canonical hostname without https://, a path or port.  |

## Details

This API retrieves product details, metadata, and status notifications for specific items within a single Shopify storefront. It requires a canonical store domain and an array of 1 to 10 store-specific product IDs. Optional parameters allow buyers to localize results by currency, country, language, and regional location.

### Use cases

- Fetch current pricing and availability for items saved in a customer shopping cart.
- Resolve store-specific product IDs obtained from a storefront search into full product details.
- Check localized product variants and regional availability based on a user's postal code and country.
- Verify whether previously stored product IDs remain active or return not-found notifications.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/shopify/storefront-lookup-catalog" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"store_domain": "www.lemsshoes.com", "product_ids": ["[]"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `store_domain` | string | Yes | Store domain, such as `www.lemsshoes.com`. Enter the canonical hostname without https://, a path or port. |
| `product_ids` | array<string> | Yes | Paste 1–10 product IDs from search in this store. In the web form, separate entries with commas. |
| `country` | string | No | Buyer's two-letter country code, such as US, CA or GB, for localized results. |
| `currency` | string | No | Three-letter currency code, such as USD, CAD or GBP. |
| `language` | string | No | Preferred language tag, such as en or en-US. |
| `region` | string | No | Buyer's state, province or region, such as CA. |
| `postal_code` | string | No | Buyer's postal or ZIP code for localized results. |
| `intent` | string | No | Optional shopping preferences or intended use. |
| `filters` | object | No | Advanced filters, such as {"available":true,"price":{"max":15000}}. Price amounts use minor currency units: 15000 means USD 150. |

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
| `messages` | A list of diagnostic, warning, or informational messages generated during the lookup. |
| `messages[].code` | Machine-readable status code for the message, such as not_found. |
| `messages[].content` | The specific query term, parameter, or product ID that triggered the message. |
| `messages[].type` | The severity classification of the message, such as info. |
| `products` | An array containing the matched product records. |

### Notes

- You must query between 1 and 10 product IDs that originate from that specific store's search, such as [shopify/storefront-search-catalog](/apis/shopify/storefront-search-catalog), rather than Global Catalog IDs.
- Enter the store_domain as a bare hostname (such as www.lemsshoes.com) without URL protocols, paths, or ports.
- Unmatched product IDs are omitted from products and reported under messages with the code not_found.
- Data comes from Shopify and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/shopify/storefront-lookup-catalog.json`](../../../catalog/models/shopify/storefront-lookup-catalog.json) · Store page: https://www.sandbase.ai/model/shopify/storefront-lookup-catalog
