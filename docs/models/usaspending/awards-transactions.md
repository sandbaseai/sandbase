# USAspending Awards Transactions API: pricing, parameters and code examples

`usaspending/awards-transactions` · data API · USAspending · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Transactions (individual actions and modifications) of one award, newest action first: obligation per action (negative for de-obligations), action type, modification number and description.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "usaspending/awards-transactions", "award_id": "CONT_IDV_W58RGZ23D0011_9700"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('usaspending/awards-transactions', {'award_id': 'CONT_IDV_W58RGZ23D0011_9700'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("usaspending/awards-transactions", {
  "award_id": "CONT_IDV_W58RGZ23D0011_9700"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "usaspending/awards-transactions", sandbase.Params{
	"award_id": "CONT_IDV_W58RGZ23D0011_9700",
})
```

Same call via the path form: `POST /v1/api/usaspending/awards-transactions` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cursor` | string |  | Cursor.  |
| `award_id` | string | yes | Award id.  |
| `page_size` | number |  | Page size.  |

## Details

This API retrieves a chronological record of individual actions and contract modifications associated with a specific federal award, ordered with the newest action first. It requires an award identifier and supports optional cursor and page size parameters for pagination. For each action, it details the obligation amount, action type, modification number, and narrative description.

### Use cases

- Track contract modifications, scope changes, and administrative updates over the lifespan of an award.
- Audit incremental funding obligations and de-obligations applied across individual transaction events.
- Inspect detailed scope descriptions for specific contract actions to monitor requirement changes.
- Verify modification numbers and action dates against internal procurement and contract compliance records.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/usaspending/awards-transactions" \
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
      "action_date": "2025-09-23",
      "action_type": "B",
      "action_type_description": "SUPPLEMENTAL AGREEMENT FOR WORK WITHIN SCOPE",
      "amount_unit": {
        "basis": "nominal dollars obligated (or de-obligated when negative) by this single action",
        "currency": "USD",
        "scale": "1"
      },
      "award_id": "CONT_IDV_W58RGZ23D0011_9700",
      "award_type": "INDEFINITE DELIVERY / INDEFINITE QUANTITY",
      "award_type_code": "IDV_B_B",
      "description": "NO-COST MODIFICATION TO INCORPORATE DFARS CLAUSE, 252.232-7002, FOR MODERNIZED TARGET ACQUISITION DESIGNATION SIGHT/PILOT NIGHT VISION SENSOR (MTADS/PNVS) SY...",
      "face_value_loan_guarantee": "0.0",
      "federal_action_obligation": "0.0",
      "modification_number": "P00005",
      "observed_at_ms": 1797168233759,
      "original_loan_subsidy_cost": "0.0",
      "source_url": "https://www.usaspending.gov/award/CONT_IDV_W58RGZ23D0011_9700",
      "source_vintage": "2026-12-13",
      "transaction_id": "CONT_TX_9700_-NONE-_W58RGZ23D0011_P00005_-NONE-_-NONE-"
    }
  ],
  "retrieved_at": "2026-12-13T13:23:53Z",
  "schema_version": "1.0.0",
  "source_updated_at": "2026-12-13",
  "source_url": "https://api.usaspending.gov/api/v2/transactions/",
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
| `award_id` | The unique federal award identifier corresponding to the requested transaction history. |
| `next_cursor` | The pagination token required to fetch the next set of records, or null when all records have been returned. |
| `records[].transaction_id` | The unique identifier assigned to the specific transaction or modification action. |
| `records[].action_date` | The date when the action or modification was executed, formatted as YYYY-MM-DD. |
| `records[].action_type_description` | The plain-text description of the action type, such as a supplemental agreement or no-cost extension. |
| `records[].modification_number` | The official procurement modification identifier assigned to the specific contract change. |
| `records[].federal_action_obligation` | The nominal USD amount obligated or de-obligated (negative) by this specific transaction, expressed as a string. |
| `records[].description` | Narrative summary detailing the work scope, clause inclusion, or purpose of the action. |
| `records[].award_type` | The category classification of the parent award, such as INDEFINITE DELIVERY / INDEFINITE QUANTITY. |

### Notes

- Award IDs must follow standard federal format (for example, CONT_IDV_W58RGZ23D0011_9700), which can be discovered via [usaspending/awards-award-search](/apis/usaspending/awards-award-search).
- Pagination uses cursor-based navigation; pass the returned next_cursor value into the cursor parameter of the next request.
- Funding values are reported in nominal USD as strings, where negative numbers represent de-obligations.
- To retrieve parent award summary metadata rather than individual modification events, use [usaspending/awards-award](/apis/usaspending/awards-award).
- Data comes from USAspending and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/usaspending/awards-transactions.json`](../../../catalog/models/usaspending/awards-transactions.json) · Store page: https://www.sandbase.ai/model/usaspending/awards-transactions
