# Companies House Officer Appointments API: pricing, parameters and code examples

`companies-house/officer-appointments` · data API · Companies House · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Read one page of appointments for an officer identifier returned by the website, optionally current appointments only.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "companies-house/officer-appointments", "officer_id": "uJ_F_UGCbPiYELlJ_fHc-J_goqo"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('companies-house/officer-appointments', {'officer_id': 'uJ_F_UGCbPiYELlJ_fHc-J_goqo'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("companies-house/officer-appointments", {
  "officer_id": "uJ_F_UGCbPiYELlJ_fHc-J_goqo"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "companies-house/officer-appointments", sandbase.Params{
	"officer_id": "uJ_F_UGCbPiYELlJ_fHc-J_goqo",
})
```

Same call via the path form: `POST /v1/api/companies-house/officer-appointments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | One page per call. 1000 is a tool request bound, not a guarantee of source coverage.  |
| `officer_id` | string | yes | Pattern: ^[A-Za-z0-9_-]{1,200}$.  |
| `current_only` | boolean |  | Current only.  |

## Details

Read one page of appointments for an officer identifier returned by the website, optionally current appointments only.

### When to use

Read one page of appointments for an officer identifier returned by the website, optionally current appointments only.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/companies-house/officer-appointments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"officer_id": "uJ_F_UGCbPiYELlJ_fHc-J_goqo"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `current_only` | boolean | No | Current only. |
| `officer_id` | string | Yes | Pattern: ^[A-Za-z0-9_-]{1,200}$. |
| `page` | number | No | One page per call. 1000 is a tool request bound, not a guarantee of source coverage. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count_summary": "Total number of appointments 1",
  "current_only": false,
  "observed_at_ms": 1797128931187,
  "officer_id": "uJ_F_UGCbPiYELlJ_fHc-J_goqo",
  "officer_name": "Christopher Jon TAYLOR",
  "pagination": {
    "end_reason": "no_next_link",
    "limited_by_source": false,
    "next_cursor": null,
    "next_page": null,
    "next_url": null,
    "page": 1,
    "previous_cursor": null,
    "previous_page": null,
    "previous_url": null,
    "source_result_limit": null,
    "total_reported": null
  },
  "records": [
    {
      "appointed_on": "14 April 2025",
      "appointment_status": "Active",
      "company_name": "TESCO PLC",
      "company_number": "00445790",
      "company_status": "Active",
      "company_url": "https://find-and-update.company-information.service.gov.uk/company/00445790",
      "fields": [
        {
          "label": "Company status",
          "value": "Active"
        }
      ],
      "resigned_on": null,
      "role": "Secretary"
    }
  ],
  "returned": 1,
  "source_url": "https://find-and-update.company-information.service.gov.uk/officers/uJ_F_UGCbPiYELlJ_fHc-J_goqo/appointments?page=1",
  "state": "found"
}
```

### Notes

- Data comes from Companies House through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/companies-house/officer-appointments.json`](../../../catalog/models/companies-house/officer-appointments.json) · Store page: https://www.sandbase.ai/model/companies-house/officer-appointments
