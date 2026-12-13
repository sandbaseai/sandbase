# Shopify Catalog Search Catalog API: pricing, parameters and code examples

`shopify/catalog-search-catalog` · data API · Shopify · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Search products across Shopify merchants by query, such as trail running shoes under $150.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "shopify/catalog-search-catalog"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('shopify/catalog-search-catalog', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("shopify/catalog-search-catalog", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "shopify/catalog-search-catalog", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/shopify/catalog-search-catalog` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `like` | array |  | Advanced similarity search instead of, or alongside, query. Provide up to two items as {"id":"gid://shopify/..."} or {"image":{"content_type":"image/jpeg","data":"<base64>"}}.  |
| `view` | string |  | Advanced Shopify output view. Leave empty for the default representation.  |
| `limit` | number |  | Number of products per page, from 1 to 50. Shopify defaults to 10.  |
| `query` | string |  | What are you looking for? For example: `trail running shoes`. Required unless using like for similarity search.  |
| `cursor` | string |  | For the next page, paste pagination.cursor from the previous response and keep the same search and filters.  |
| `intent` | string |  | Optional shopping preferences or intended use.  |
| `region` | string |  | Buyer's state, province or region, such as CA.  |
| `country` | string |  | Buyer's two-letter country code, such as US, CA or GB, for localized results.  |
| `filters` | object |  | Advanced filters, such as {"available":true,"price":{"max":15000}}. Price amounts use minor currency units: 15000 means USD 150.  |
| `currency` | string |  | Three-letter currency code, such as USD, CAD or GBP.  |
| `language` | string |  | Preferred language tag, such as en or en-US.  |
| `catalog_id` | string |  | Optional saved Shopify catalog ID to restrict the search.  |
| `postal_code` | string |  | Buyer's postal or ZIP code for localized results.  |

## Details

Product records, product metadata and optional messages. Search includes pagination.cursor/has_next_page; repeat the original query with the returned cursor.

### When to use

Search products across Shopify merchants by query, such as trail running shoes under $150. Narrow results by country and use limit and cursor to page through them. Results are estimates, not an exhaustive merchant inventory.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/shopify/catalog-search-catalog" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | No | What are you looking for? For example: `trail running shoes`. Required unless using like for similarity search. |
| `country` | string | No | Buyer's two-letter country code, such as US, CA or GB, for localized results. |
| `limit` | number | No | Number of products per page, from 1 to 50. Shopify defaults to 10. |
| `currency` | string | No | Three-letter currency code, such as USD, CAD or GBP. |
| `language` | string | No | Preferred language tag, such as en or en-US. |
| `cursor` | string | No | For the next page, paste pagination.cursor from the previous response and keep the same search and filters. |
| `region` | string | No | Buyer's state, province or region, such as CA. |
| `postal_code` | string | No | Buyer's postal or ZIP code for localized results. |
| `intent` | string | No | Optional shopping preferences or intended use. |
| `filters` | object | No | Advanced filters, such as {"available":true,"price":{"max":15000}}. Price amounts use minor currency units: 15000 means USD 150. |
| `like` | array<string> | No | Advanced similarity search instead of, or alongside, query. Provide up to two items as {"id":"gid://shopify/..."} or {"image":{"content_type":"image/jpeg","data":"<base64>"}}. |
| `catalog_id` | string | No | Optional saved Shopify catalog ID to restrict the search. |
| `view` | string | No | Advanced Shopify output view. Leave empty for the default representation. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "4c9a7cc18f7720e1949e6087aa197f7113aca0c7cb8b0e0b937f107aca2f9923",
      "capability": "catalog/search_catalog",
      "error": {
        "code": "missing_option",
        "message": "catalog/search_catalog requires one of query or like.",
        "status": 400
      },
      "feedbackRef": "adTdz_FHuhH",
      "feedbackToken": "v1.WyI0YzlhN2NjMThmNzcyMGUxOTQ5ZTYwODdhYTE5N2Y3MTEzYWNhMGM3Y2I4YjBlMGI5MzdmMTA3YWNhMmY5OTIzIiwic2hvcGlmeSIsImNhdGFsb2cvc2VhcmNoX2NhdGFsb2ciLDE3OTcxNTA2MTBd.E...",
      "provider": "shopify"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from Shopify through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/shopify/catalog-search-catalog.json`](../../../catalog/models/shopify/catalog-search-catalog.json) · Store page: https://www.sandbase.ai/model/shopify/catalog-search-catalog
