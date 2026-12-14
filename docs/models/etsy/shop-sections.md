# Etsy Shop Sections API: pricing, parameters and code examples

`etsy/shop-sections` · data API · Etsy · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

You have a shop_id from a listing and want the shop's catalog structure and active listing counts.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "etsy/shop-sections", "shop_id": 38814377}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('etsy/shop-sections', {'shop_id': 38814377})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("etsy/shop-sections", {
  "shop_id": 38814377
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "etsy/shop-sections", sandbase.Params{
	"shop_id": 38814377,
})
```

Same call via the path form: `POST /v1/api/etsy/shop-sections` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `shop_id` | number | yes | Numeric Etsy shop id (listing.shop.shop_id).  |

## Details

This API retrieves the custom product categories configured by an Etsy shop along with active listing metrics. It requires a numeric shop identifier as input. The response details the shop's total active inventory and an array of individual sections.

### Use cases

- Mapping an Etsy seller's catalog taxonomy and section structure.
- Measuring listing distribution across different product lines within a shop.
- Auditing whether a seller organizes products into custom categories or leaves inventory uncategorized.
- Tracking aggregate shop size through total active listing counts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/etsy/shop-sections" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"shop_id": 38814377}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `shop_id` | number | Yes | Numeric Etsy shop id (listing.shop.shop_id). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "active_listing_total": 0,
  "count": 0,
  "observed_at_ms": 1797239610684,
  "sections": [],
  "shop_id": 38814377
}
```

### Response fields

| Field | Meaning |
|---|---|
| `active_listing_total` | Total number of active product listings currently published across the shop. |
| `count` | Total number of custom sections returned in the sections array. |
| `observed_at_ms` | Unix epoch timestamp in milliseconds indicating when the shop data was collected. |
| `sections` | List of custom category sections configured by the shop owner, empty if none exist. |
| `shop_id` | Numeric Etsy shop identifier matching the requested input. |

### Notes

- The required numeric shop_id can be obtained from the shop metadata via the [etsy/listing](/apis/etsy/listing) API.
- An empty sections array indicates that the seller has not configured any custom shop categories.
- This endpoint provides section-level counts and structure only; listing enumeration per section is not supported.
- Data comes from Etsy and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/etsy/shop-sections.json`](../../../catalog/models/etsy/shop-sections.json) · Store page: https://www.sandbase.ai/model/etsy/shop-sections
