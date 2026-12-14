# USAspending Awards Subawards API: pricing, parameters and code examples

`usaspending/awards-subawards` · data API · USAspending · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Subawards reported under one prime award (FSRS data), newest first: subaward number, sub-recipient name, amount, action date and description.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

This API retrieves subawards reported under a specified prime federal award from FSRS data, sorted in reverse chronological order. It requires a prime `award_id` and accepts optional pagination parameters like `cursor` and `page_size`. Responses include sub-recipient names, subaward dollar amounts, action dates, and descriptions.

### Use cases

- Audit subcontracting distribution and tier-one partner spending for a specific prime contract.
- Track federal funding flows to small or specialized vendors acting as sub-recipients.
- Cross-reference reported subaward task descriptions with prime contract deliverables.
- Monitor sub-recipient compliance and reporting timelines against prime award milestones.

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

### Response fields

| Field | Meaning |
|---|---|
| `award_id` | The unique identifier of the prime award queried, formatted as a string such as CONT_IDV_W58RGZ23D0011_9700. |
| `complete` | A boolean indicating whether all available subaward records have been fetched across pagination requests. |
| `next_cursor` | An opaque string used to retrieve the next page of results, or null if no further pages exist. |
| `page.size` | The number of subaward records returned in the current page response. |
| `records[].subaward_id` | The unique internal system identifier for the specific subaward. |
| `records[].subaward_number` | The external subaward or subcontract number assigned by the prime recipient. |
| `records[].recipient_name` | The legal name of the entity receiving the subaward. |
| `records[].amount` | The monetary value of the subaward expressed as a string in nominal USD. |
| `records[].action_date` | The date the subaward action was executed, formatted as YYYY-MM-DD. |
| `records[].description` | A text description of the goods, services, or work performed under the subaward. |

### Notes

- Pagination uses cursor-based navigation; pass `next_cursor` into the `cursor` request field to fetch subsequent records up to `page.max_pages`.
- When an award contains no subawards, the API returns an empty `records` array accompanied by an entry in the `warnings` list.
- To find valid prime award IDs or inspect the overarching contract details, query [usaspending/awards-award-search](/apis/usaspending/awards-award-search) or [usaspending/awards-award](/apis/usaspending/awards-award).
- Data comes from USAspending and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/usaspending/awards-subawards.json`](../../../catalog/models/usaspending/awards-subawards.json) · Store page: https://www.sandbase.ai/model/usaspending/awards-subawards
