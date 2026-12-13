# Georgia Corporations Get Business API: pricing, parameters and code examples

`georgia-sos/get-business` · data API · Georgia Secretary of State · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

After search_businesses, with the business_id of a row, for the full registry record of one entity.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "georgia-sos/get-business", "business_id": "567669"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('georgia-sos/get-business', {'business_id': '567669'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("georgia-sos/get-business", {
  "business_id": "567669"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "georgia-sos/get-business", sandbase.Params{
	"business_id": "567669",
})
```

Same call via the path form: `POST /v1/api/georgia-sos/get-business` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `business_id` | string | yes | The site's internal numeric business id from search_businesses (e.g. 567669). This is not the public control number; search by control_number first to resolve one. Pattern: ^[0-9]{1,12}$.  |

## Details

Entity detail (POST /BusinessSearch/BusinessInformation, fromSearch=false): business name, control number, business type, status, business purpose, principal office address, date of formation / registration, jurisdiction (the site labels it 'Jurisdiction' for foreign entities and 'State of Formation' for domestic ones), last annual registration year, registered agent (name, physical address, county) and the officer grid (name, title, business address). Any other labelled value the page shows (e.g. 'Dissolved Date') is kept verbatim under additional_details. The site's placeholder 'NONE' is reported as null. An unknown business_id renders the site's blank template and is reported as not_found.

### When to use

After search_businesses, with the business_id of a row, for the full registry record of one entity.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/georgia-sos/get-business" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"business_id": "567669"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `business_id` | string | Yes | The site's internal numeric business id from search_businesses (e.g. 567669). This is not the public control number; search by control_number first to resolve one. Pattern: ^[0-9]{1,12}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "additional_details": {},
  "business_id": "567669",
  "business_name": "DELTA AIR LINES, INC.",
  "business_purpose": null,
  "business_type": "Foreign Profit Corporation",
  "control_number": "H853425",
  "formation_date": "1967-05-10",
  "jurisdiction": "Delaware",
  "last_annual_registration_year": 2026,
  "observed_at_ms": 1797167796320,
  "officers": [
    {
      "business_address": "1030 Delta Blvd, Dept 982, Atlanta, GA, 30354, USA",
      "name": "Daniel C. Janki",
      "title": "CFO"
    }
  ],
  "principal_office_address": "1030 Delta Blvd, Dept 982, Atlanta, GA, 30354, USA",
  "registered_agent": {
    "county": "Gwinnett",
    "name": "Corporation Service Company",
    "physical_address": "2 SUN COURT, SUITE 400, PEACHTREE CORNERS, GA, 30092, USA"
  },
  "source_url": "https://ecorp.sos.ga.gov/BusinessSearch/BusinessInformation",
  "status": "Active/Compliance"
}
```

### Notes

- Data comes from Georgia Corporations through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/georgia-sos/get-business.json`](../../../catalog/models/georgia-sos/get-business.json) · Store page: https://www.sandbase.ai/model/georgia-sos/get-business
