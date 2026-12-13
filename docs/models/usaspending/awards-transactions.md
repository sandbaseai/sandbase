# USAspending Awards Transactions API: pricing, parameters and code examples

`usaspending/awards-transactions` · data API · USAspending · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Transactions (individual actions and modifications) of one award, newest action first: obligation per action (negative for de-obligations), action type, modification number and description.

## Pricing

- **$0.01 per call** (USD)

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

Transactions (individual actions and modifications) of one award, newest action first: obligation per action (negative for de-obligations), action type, modification number and description. Paged with a cursor.

### When to use

Transactions (individual actions and modifications) of one award, newest action first: obligation per action (negative for de-obligations), action type, modification number and description. Paged with a cursor.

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

### Notes

- Data comes from USAspending through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/usaspending/awards-transactions.json`](../../../catalog/models/usaspending/awards-transactions.json) · Store page: https://www.sandbase.ai/model/usaspending/awards-transactions
