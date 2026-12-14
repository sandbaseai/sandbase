# Companies House Officers API: pricing, parameters and code examples

`companies-house/officers` · data API · Companies House · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Read one company-officer page, including public appointment details; optionally current officers only.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "companies-house/officers", "company_number": "00445790"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('companies-house/officers', {'company_number': '00445790'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("companies-house/officers", {
  "company_number": "00445790"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "companies-house/officers", sandbase.Params{
	"company_number": "00445790",
})
```

Same call via the path form: `POST /v1/api/companies-house/officers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | One page per call. 1000 is a tool request bound, not a guarantee of source coverage.  |
| `current_only` | boolean |  | Current only.  |
| `company_number` | string | yes | Eight-character company number, retaining prefixes and leading zeros. Pattern: ^[A-Z0-9]{8}$.  |

## Details

This API retrieves a page of public officer appointment records for a specified UK company, including roles such as directors and secretaries. It requires an eight-character company number, with optional parameters to filter for active officers only and paginate through results.

### Use cases

- Audit current board members and corporate secretaries for regulatory compliance.
- Track historical officer resignations and appointment dates for corporate investigations.
- Extract unique officer identifiers to cross-reference directorships across multiple companies.
- Verify corporate leadership and registered correspondence addresses during customer onboarding.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/companies-house/officers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_number": "00445790"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company_number` | string | Yes | Eight-character company number, retaining prefixes and leading zeros. Pattern: ^[A-Z0-9]{8}$. |
| `current_only` | boolean | No | Current only. |
| `page` | number | No | One page per call. 1000 is a tool request bound, not a guarantee of source coverage. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "company_name": "TESCO PLC",
  "company_number": "00445790",
  "count_summary": "75 officers / 63 resignations",
  "current_only": false,
  "observed_at_ms": 1797128932618,
  "pagination": {
    "end_reason": null,
    "limited_by_source": false,
    "next_cursor": null,
    "next_page": 2,
    "next_url": "https://find-and-update.company-information.service.gov.uk/company/00445790/officers?page=2",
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
      "fields": [
        {
          "label": "Correspondence address",
          "value": "Tesco House, Shire Park, Kestrel Way, Welwyn Garden City, United Kingdom, AL7 1GA"
        }
      ],
      "name": "TAYLOR, Christopher Jon",
      "officer_id": "uJ_F_UGCbPiYELlJ_fHc-J_goqo",
      "resigned_on": null,
      "role": "Secretary",
      "status": "Active",
      "url": "https://find-and-update.company-information.service.gov.uk/officers/uJ_F_UGCbPiYELlJ_fHc-J_goqo/appointments"
    }
  ],
  "returned": 35,
  "source_url": "https://find-and-update.company-information.service.gov.uk/company/00445790/officers?page=1",
  "state": "found"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `company_name` | The legal registered name of the company. |
| `company_number` | The eight-character alphanumeric identifier of the company. |
| `count_summary` | A summary string reporting the total count of officers and resignations. |
| `pagination.next_page` | The page number for the next set of officer records, or null if on the last page. |
| `records[].name` | The full name of the officer formatted as surname followed by given names. |
| `records[].officer_id` | The unique identifier string assigned to the officer. |
| `records[].role` | The corporate role held by the officer, such as Director or Secretary. |
| `records[].status` | The operational status of the appointment, such as Active. |
| `records[].appointed_on` | The date the appointment began, expressed as day, month, and year text. |
| `records[].fields[].value` | The value for an appointment metadata field, such as a correspondence address or month and year of birth. |

### Notes

- The company_number parameter must be an eight-character alphanumeric string preserving all leading zeros and standard prefixes.
- Results can be restricted to currently appointed officers by setting current_only to true.
- You can take the records[].officer_id value to look up an individual's full appointment history across all companies using [companies-house/officer-appointments](/apis/companies-house/officer-appointments).
- Data comes from Companies House and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/companies-house/officers.json`](../../../catalog/models/companies-house/officers.json) · Store page: https://www.sandbase.ai/model/companies-house/officers
