# USAspending Awards Subawards API: pricing, parameters and code examples

`usaspending/awards-subawards` · data API · USAspending · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Subawards reported under one prime award (FSRS data), newest first: subaward number, sub-recipient name, amount, action date and description.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "usaspending/awards-subawards", "award_id": "CONT_IDV_W58RGZ23D0011_9700"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('usaspending/awards-subawards', {'award_id': 'CONT_IDV_W58RGZ23D0011_9700'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("usaspending/awards-subawards", {
  "award_id": "CONT_IDV_W58RGZ23D0011_9700"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "usaspending/awards-subawards", sandbase.Params{
	"award_id": "CONT_IDV_W58RGZ23D0011_9700",
})
```

Same call via the path form: `POST /v1/api/usaspending/awards-subawards` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cursor` | string |  | Cursor.  |
| `award_id` | string | yes | Award id.  |
| `page_size` | number |  | Page size.  |

## Details

Subawards reported under one prime award (FSRS data), newest first: subaward number, sub-recipient name, amount, action date and description. Paged with a cursor; an award with no subawards answers an empty page with a warning.

### When to use

Subawards reported under one prime award (FSRS data), newest first: subaward number, sub-recipient name, amount, action date and description. Paged with a cursor; an award with no subawards answers an empty page with a warning.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/usaspending/awards-subawards" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"award_id": "CONT_IDV_W58RGZ23D0011_9700"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `award_id` | string | Yes | Award id. |
| `cursor` | string | No | Cursor. |
| `page_size` | number | No | Page size. |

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
      "action_date": "2025-05-12",
      "amount": "6357.0",
      "amount_unit": {
        "basis": "nominal subaward dollars as reported by the prime recipient (FSRS)",
        "currency": "USD",
        "scale": "1"
      },
      "description": "FAN CENTRIFUGAL",
      "observed_at_ms": 1797168233143,
      "prime_award_id": "CONT_IDV_W58RGZ23D0011_9700",
      "recipient_name": "DYNAMIC AIR ENGINEERING, INC.",
      "source_url": "https://www.usaspending.gov/award/CONT_IDV_W58RGZ23D0011_9700",
      "source_vintage": "2026-12-13",
      "subaward_id": "11794366",
      "subaward_number": "4106546694"
    }
  ],
  "retrieved_at": "2026-12-13T13:23:53Z",
  "schema_version": "1.0.0",
  "source_updated_at": "2026-12-13",
  "source_url": "https://api.usaspending.gov/api/v2/subawards/",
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
Machine-readable: [`catalog/models/usaspending/awards-subawards.json`](../../../catalog/models/usaspending/awards-subawards.json) · Store page: https://www.sandbase.ai/model/usaspending/awards-subawards
