# Yahoo Auctions Japan Category Facets API: pricing, parameters and code examples

`yahoo-auctions-jp/category-facets` · data API · Yahoo! Auctions Japan · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To discover category ids to pass to search, or to see brand and price distribution for a category or keyword.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "yahoo-auctions-jp/category-facets"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('yahoo-auctions-jp/category-facets', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("yahoo-auctions-jp/category-facets", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "yahoo-auctions-jp/category-facets", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/yahoo-auctions-jp/category-facets` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `query` | string |  | Query.  |
| `status` | string |  | Status.  |
| `category_id` | number |  | Category id.  |

## Details

This API returns the category hierarchy, brand counts, and price-bracket distributions for Yahoo! Auctions Japan. It accepts an optional category ID, keyword search query, and auction status filter. Category ID 0 represents the root category level.

### Use cases

- Discover valid category IDs and child category hierarchies for query filtering.
- Inspect price bracket distributions across specific auction categories.
- Identify prominent brands and their listing counts within a product category.
- Verify whether a category node is a terminal leaf before running item searches.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/yahoo-auctions-jp/category-facets" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category_id` | number | No | Category id. |
| `query` | string | No | Query. |
| `status` | string | No | Status. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "brands": [
    {
      "count": 3769997,
      "id": 128479,
      "kana_name": "ディクセル",
      "name": "DIXCEL",
      "url": "https://auctions.yahoo.co.jp/brand/28479"
    }
  ],
  "category_id": 0,
  "children": [
    {
      "count": 0,
      "id": 23336,
      "is_leaf": false,
      "name": "コンピュータ"
    }
  ],
  "country": "JP",
  "currency": "JPY",
  "current": {
    "count": 122710216,
    "id": 0,
    "is_leaf": false,
    "name": "すべて"
  },
  "observed_at_ms": 1797167731330,
  "parent": null,
  "price_ranges": [
    {
      "count": 122609253,
      "from": 0,
      "to": 1270999
    }
  ],
  "query": null,
  "status": "OPEN"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `current.id` | The unique numeric identifier of the currently inspected category. |
| `current.count` | Total number of auction listings present in the current category. |
| `children[].id` | The numeric identifier for a child subcategory. |
| `children[].is_leaf` | Boolean flag indicating whether the child category has no further subcategories. |
| `brands[].name` | Display name of a top brand found within the category. |
| `brands[].count` | Total number of listings tagged with the specified brand. |
| `price_ranges[].from` | Lower boundary of the price range bucket in JPY. |
| `price_ranges[].to` | Upper boundary of the price range bucket in JPY. |
| `observed_at_ms` | Timestamp in milliseconds when the facet data was captured. |

### Notes

- When category_id is 0 (the root level), parent is null and children[].count returns 0 because top-level child counts are not precomputed.
- Amounts in price_ranges are denominated in Japanese Yen (JPY).
- Use discovered category IDs with [yahoo-auctions-jp/search](/apis/yahoo-auctions-jp/search) to retrieve matching item listings.
- Data comes from Yahoo Auctions Japan and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/yahoo-auctions-jp/category-facets.json`](../../../catalog/models/yahoo-auctions-jp/category-facets.json) · Store page: https://www.sandbase.ai/model/yahoo-auctions-jp/category-facets
