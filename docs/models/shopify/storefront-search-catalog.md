# Shopify Storefront Search Catalog API: pricing, parameters and code examples

`shopify/storefront-search-catalog` · data API · Shopify · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Search products in a Shopify store by store_domain and query, or leave query empty to browse.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "shopify/storefront-search-catalog", "store_domain": "www.lemsshoes.com"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('shopify/storefront-search-catalog', {'store_domain': 'www.lemsshoes.com'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("shopify/storefront-search-catalog", {
  "store_domain": "www.lemsshoes.com"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "shopify/storefront-search-catalog", sandbase.Params{
	"store_domain": "www.lemsshoes.com",
})
```

Same call via the path form: `POST /v1/api/shopify/storefront-search-catalog` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Number of products per page, from 1 to 250. Shopify defaults to 10.  |
| `query` | string |  | What are you looking for? For example: `trail shoes`. Leave empty to browse the store.  |
| `cursor` | string |  | For the next page, paste pagination.cursor from the previous response and keep the same search and filters.  |
| `intent` | string |  | Optional shopping preferences or intended use.  |
| `region` | string |  | Buyer's state, province or region, such as CA.  |
| `country` | string |  | Buyer's two-letter country code, such as US, CA or GB, for localized results.  |
| `filters` | object |  | Advanced filters, such as {"available":true,"price":{"max":15000}}. Price amounts use minor currency units: 15000 means USD 150.  |
| `currency` | string |  | Three-letter currency code, such as USD, CAD or GBP.  |
| `language` | string |  | Preferred language tag, such as en or en-US.  |
| `postal_code` | string |  | Buyer's postal or ZIP code for localized results.  |
| `store_domain` | string | yes | Store domain, such as `www.lemsshoes.com`. Enter the canonical hostname without https://, a path or port.  |

## Details

Product records, product metadata and optional messages. Search includes pagination.cursor/has_next_page; repeat the original query with the returned cursor.

### When to use

Search products in a Shopify store by store_domain and query, or leave query empty to browse. Use limit and cursor for pagination. The store must expose Shopify's Storefront Catalog endpoint.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/shopify/storefront-search-catalog" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"store_domain": "www.lemsshoes.com"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `store_domain` | string | Yes | Store domain, such as `www.lemsshoes.com`. Enter the canonical hostname without https://, a path or port. |
| `query` | string | No | What are you looking for? For example: `trail shoes`. Leave empty to browse the store. |
| `country` | string | No | Buyer's two-letter country code, such as US, CA or GB, for localized results. |
| `limit` | number | No | Number of products per page, from 1 to 250. Shopify defaults to 10. |
| `currency` | string | No | Three-letter currency code, such as USD, CAD or GBP. |
| `language` | string | No | Preferred language tag, such as en or en-US. |
| `cursor` | string | No | For the next page, paste pagination.cursor from the previous response and keep the same search and filters. |
| `region` | string | No | Buyer's state, province or region, such as CA. |
| `postal_code` | string | No | Buyer's postal or ZIP code for localized results. |
| `intent` | string | No | Optional shopping preferences or intended use. |
| `filters` | object | No | Advanced filters, such as {"available":true,"price":{"max":15000}}. Price amounts use minor currency units: 15000 means USD 150. |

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
      "options": [],
      "url": "<url>",
      "handle": "<handle>",
      "list_price_range": {},
      "categories": [],
      "tags": [],
      "gift_card": false,
      "collections": []
    }
  ]
}
```

### Notes

- Data comes from Shopify through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/shopify/storefront-search-catalog.json`](../../../catalog/models/shopify/storefront-search-catalog.json) · Store page: https://www.sandbase.ai/model/shopify/storefront-search-catalog
