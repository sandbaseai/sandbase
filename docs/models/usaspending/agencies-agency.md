# USAspending Agencies Agency API: pricing, parameters and code examples

`usaspending/agencies-agency` · data API · USAspending · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Toptier agency overview for a fiscal year by CGAC/FREC code (097 Department of Defense, 075 Health and Human Services, 036 Veterans Affairs): name, mission, website, subtier count, DEF codes in use and the fiscal…

## Pricing

- **$0.01 per call** (USD)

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

Toptier agency overview for a fiscal year by CGAC/FREC code (097 Department of Defense, 075 Health and Human Services, 036 Veterans Affairs): name, mission, website, subtier count, DEF codes in use and the fiscal year's award obligations and transaction count.

### When to use

Toptier agency overview for a fiscal year by CGAC/FREC code (097 Department of Defense, 075 Health and Human Services, 036 Veterans Affairs): name, mission, website, subtier count, DEF codes in use and the fiscal year's award obligations and transaction count.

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

### Notes

- Data comes from USAspending through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/usaspending/agencies-agency.json`](../../../catalog/models/usaspending/agencies-agency.json) · Store page: https://www.sandbase.ai/model/usaspending/agencies-agency
