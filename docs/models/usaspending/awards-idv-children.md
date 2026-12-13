# USAspending Awards Idv Children API: pricing, parameters and code examples

`usaspending/awards-idv-children` · data API · USAspending · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Awards issued under an indefinite delivery vehicle: child awards (orders), child IDVs or grandchild awards, newest period start first, with obligated amount and period of performance.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "usaspending/awards-idv-children", "award_id": "CONT_IDV_W58RGZ23D0011_9700"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('usaspending/awards-idv-children', {'award_id': 'CONT_IDV_W58RGZ23D0011_9700'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("usaspending/awards-idv-children", {
  "award_id": "CONT_IDV_W58RGZ23D0011_9700"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "usaspending/awards-idv-children", sandbase.Params{
	"award_id": "CONT_IDV_W58RGZ23D0011_9700",
})
```

Same call via the path form: `POST /v1/api/usaspending/awards-idv-children` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cursor` | string |  | Cursor.  |
| `award_id` | string | yes | The IDV's generated_unique_award_id (CONT_IDV_…).  |
| `page_size` | number |  | Page size.  |
| `relationship` | string |  | Relationship.  |

## Details

Awards issued under an indefinite delivery vehicle: child awards (orders), child IDVs or grandchild awards, newest period start first, with obligated amount and period of performance. Paged with a cursor.

### When to use

Awards issued under an indefinite delivery vehicle: child awards (orders), child IDVs or grandchild awards, newest period start first, with obligated amount and period of performance. Paged with a cursor.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/usaspending/awards-idv-children" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"award_id": "CONT_IDV_W58RGZ23D0011_9700"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `award_id` | string | Yes | The IDV's generated_unique_award_id (CONT_IDV_…). |
| `cursor` | string | No | Cursor. |
| `page_size` | number | No | Page size. |
| `relationship` | string | No | Relationship. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "award_id": "CONT_IDV_W58RGZ23D0011_9700",
  "complete": true,
  "next_cursor": null,
  "page": {
    "max_pages": 500,
    "number": 1,
    "size": 20
  },
  "records": [
    {
      "amount_unit": {
        "basis": "nominal dollars obligated on the child award to date",
        "currency": "USD",
        "scale": "1"
      },
      "award_type": "DELIVERY ORDER",
      "awarding_agency": {
        "id": 1188,
        "toptier": "Department of Defense"
      },
      "description": "MODERNIZED TARGET ACQUISITION DESIGNATION SIGHT/PILOT NIGHT VISION SENSOR (MTADS/PNVS)",
      "funding_agency": {
        "id": 1188,
        "toptier": "Department of Defense"
      },
      "generated_unique_award_id": "CONT_AWD_W58RGZ25F0254_9700_W58RGZ23D0011_9700",
      "internal_id": "186599679",
      "obligated_amount": "23345638.44",
      "observed_at_ms": 1797168232403,
      "parent_generated_unique_award_id": "CONT_IDV_W58RGZ23D0011_9700",
      "period_of_performance": {
        "current_end": "2029-08-31",
        "last_date_to_order": null,
        "start": "2025-06-06"
      },
      "piid": "W58RGZ25F0254",
      "relationship": "child_awards",
      "source_url": "https://www.usaspending.gov/award/CONT_AWD_W58RGZ25F0254_9700_W58RGZ23D0011_9700",
      "source_vintage": "2026-12-13"
    }
  ],
  "relationship": "child_awards",
  "retrieved_at": "2026-12-13T13:23:52Z",
  "schema_version": "1.0.0",
  "source_updated_at": "2026-12-13",
  "source_url": "https://api.usaspending.gov/api/v2/idvs/awards/",
  "units": {
    "basis": "nominal dollars as published by USAspending",
    "currency": "USD",
    "scale": "1"
  },
  "upstream_requests": 2,
  "warnings": []
}
```

### Notes

- Data comes from USAspending through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/usaspending/awards-idv-children.json`](../../../catalog/models/usaspending/awards-idv-children.json) · Store page: https://www.sandbase.ai/model/usaspending/awards-idv-children
