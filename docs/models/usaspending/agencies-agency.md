# USAspending Agencies Agency API: pricing, parameters and code examples

`usaspending/agencies-agency` · data API · USAspending · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Toptier agency overview for a fiscal year by CGAC/FREC code (097 Department of Defense, 075 Health and Human Services, 036 Veterans Affairs): name, mission, website, subtier count, DEF codes in use and the fiscal…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "usaspending/agencies-agency", "toptier_code": "097"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('usaspending/agencies-agency', {'toptier_code': '097'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("usaspending/agencies-agency", {
  "toptier_code": "097"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "usaspending/agencies-agency", sandbase.Params{
	"toptier_code": "097",
})
```

Same call via the path form: `POST /v1/api/usaspending/agencies-agency` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `fiscal_year` | number |  | Omitted = the current fiscal year.  |
| `toptier_code` | string | yes | Pattern: ^[0-9]{3,4}$.  |

## Details

This API retrieves a profile and high-level financial overview for a specific U.S. federal toptier agency for a designated fiscal year. Requests require a 3- to 4-digit CGAC or FREC toptier agency code, with an optional fiscal year parameter that defaults to the current year when omitted.

### Use cases

- Look up an agency's mission statement, official website, and congressional justification links.
- Check the total obligated award amounts and transaction counts for an agency within a given fiscal year.
- Determine the number of operational subtier agencies managed by a toptier department.
- Inspect active Disaster Emergency Fund (DEF) codes assigned to an agency for emergency spending tracking.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/usaspending/agencies-agency" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"toptier_code": "097"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `fiscal_year` | number | No | Omitted = the current fiscal year. |
| `toptier_code` | string | Yes | Pattern: ^[0-9]{3,4}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "complete": true,
  "next_cursor": null,
  "records": [
    {
      "abbreviation": "DOD",
      "about_agency_data": "For reasons of national security, Department of Defense (including Army, Navy, Air Force, and DOD itself) contract and IDV data is subject to a 90-day public...",
      "agency_id": 1173,
      "awards_summary": {
        "amount_unit": {
          "basis": "transaction-level award obligations in the fiscal year",
          "currency": "USD",
          "scale": "1"
        },
        "latest_action_date": "2026-12-10T00:00:00",
        "obligations": "1809646446.84",
        "transaction_count": 3021
      },
      "congressional_justification_url": "https://www.defense.gov/cj",
      "def_codes": [],
      "fiscal_year": 2027,
      "mission": "The mission of the Department of Defense is to provide the military forces needed to deter war and to protect the security of our country.",
      "name": "Department of Defense",
      "observed_at_ms": 1797168234174,
      "source_messages": [],
      "source_url": "https://api.usaspending.gov/api/v2/agency/097/?fiscal_year=2027",
      "source_vintage": "2026-12-13",
      "subtier_agency_count": 36,
      "toptier_code": "097",
      "website": "https://www.defense.gov/"
    }
  ],
  "retrieved_at": "2026-12-13T13:23:54Z",
  "schema_version": "1.0.0",
  "source_updated_at": "2026-12-13",
  "source_url": "https://api.usaspending.gov/api/v2/agency/097/",
  "units": {
    "basis": "nominal dollars as published by USAspending",
    "currency": "USD",
    "scale": "1"
  },
  "upstream_requests": 3,
  "warnings": []
}
```

### Response fields

| Field | Meaning |
|---|---|
| `records[].toptier_code` | The 3- or 4-digit CGAC or FREC code identifying the toptier federal agency. |
| `records[].name` | The official name of the federal agency. |
| `records[].fiscal_year` | The federal fiscal year associated with the reported financial figures. |
| `records[].subtier_agency_count` | The total count of subordinate or subtier agencies operating under this toptier department. |
| `records[].awards_summary.obligations` | Total award obligations in nominal USD recorded for the agency during the fiscal year, expressed as a numeric string. |
| `records[].awards_summary.transaction_count` | The integer count of award transactions executed by the agency during the fiscal year. |
| `records[].awards_summary.latest_action_date` | The ISO 8601 timestamp representing the most recent award transaction action date recorded in the fiscal year. |
| `records[].def_codes` | An array of Disaster Emergency Fund codes associated with the agency's spending. |
| `records[].about_agency_data` | Notes or reporting caveats regarding the agency's submitted data, including public disclosure delays. |

### Notes

- The required `toptier_code` parameter must match the regex pattern `^[0-9]{3,4}$`, such as `097` for the Department of Defense.
- If `fiscal_year` is omitted from the request, the API defaults to the current federal fiscal year.
- To review specific funding contracts or grants behind the aggregate figures, query [usaspending/awards-award-search](/apis/usaspending/awards-award-search) or examine individual award actions with [usaspending/awards-transactions](/apis/usaspending/awards-transactions).
- Data comes from USAspending and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/usaspending/agencies-agency.json`](../../../catalog/models/usaspending/agencies-agency.json) · Store page: https://www.sandbase.ai/model/usaspending/agencies-agency
