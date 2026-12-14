# StockX Browse Options API: pricing, parameters and code examples

`stockx/browse-options` · data API · StockX · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Look up valid sort ids and brand aliases before calling search_products or browse_products.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "stockx/browse-options"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('stockx/browse-options', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("stockx/browse-options", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "stockx/browse-options", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/stockx/browse-options` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `country` | string |  | StockX market: US (prices in USD) or GB (prices in GBP). Other markets exist upstream but were not verified.  |

## Details

This API returns valid sorting parameters, top brand aliases, and trending brand aliases from StockX. It accepts an optional country parameter to retrieve settings specific to regional markets.

### Use cases

- Retrieve valid sort identifiers to pass into product search and browse endpoints.
- Display current top and trending brand lists in a catalog navigation menu.
- Map sorting labels and ascending or descending orders for user-facing filters.
- Monitor shifts in trending brand rankings across different regional markets.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/stockx/browse-options" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `country` | string | No | StockX market: US (prices in USD) or GB (prices in GBP). Other markets exist upstream but were not verified. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "country": "US",
  "observed_at_ms": 1797150616692,
  "sorts": [
    {
      "id": "featured",
      "name": "Featured",
      "order": "DESC",
      "seo_url_key": "featured-desc"
    }
  ],
  "top_brands": [
    {
      "alias": "jordan",
      "name": "Jordan"
    }
  ],
  "trending_brands": [
    {
      "alias": "nike",
      "name": "Nike"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `country` | Two-letter market country code for the returned configuration, such as US. |
| `observed_at_ms` | Unix timestamp in milliseconds recording when the data was retrieved. |
| `sorts[].id` | Sorting identifier accepted by browse and search query parameters. |
| `sorts[].name` | Human-readable label for the sort option. |
| `sorts[].order` | Sort direction, represented as ASC or DESC. |
| `sorts[].seo_url_key` | Slug used in site URLs to represent the sort configuration. |
| `top_brands[].alias` | URL-friendly slug used to identify a top brand. |
| `top_brands[].name` | Display name of a top brand. |
| `trending_brands[].alias` | URL-friendly slug used to identify a trending brand. |

### Notes

- Pass the returned `sorts[].id` values into [stockx/search-products](/apis/stockx/search-products) or [stockx/browse-products](/apis/stockx/browse-products) to control result ordering.
- The country parameter accepts ISO 3166-1 alpha-2 codes, with US and GB being verified upstream markets.
- This endpoint returns a fixed set of options and does not take pagination parameters.
- Data comes from StockX and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/stockx/browse-options.json`](../../../catalog/models/stockx/browse-options.json) · Store page: https://www.sandbase.ai/model/stockx/browse-options
