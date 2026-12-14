# Georgia Corporations Get Business API: pricing, parameters and code examples

`georgia-sos/get-business` · data API · Georgia Secretary of State · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

After search_businesses, with the business_id of a row, for the full registry record of one entity.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

This API retrieves complete entity registration details for a single Georgia business using its internal numeric ID. It returns profile information including current status, jurisdiction, registered agent data, and the officer list. Use it after finding an entity with the search endpoint to fetch its full corporate record.

### Use cases

- Retrieving the current registered agent and physical address for legal notice service.
- Verifying a Georgia entity's active compliance status and formation date before entering a contract.
- Extracting officer names, titles, and corporate business addresses for KYC onboarding.
- Confirming foreign entity details, including original state of formation and registration currency.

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

### Response fields

| Field | Meaning |
|---|---|
| `business_id` | The internal numeric identifier assigned to the entity by the state registry. |
| `control_number` | The public alphanumeric corporate control number issued by the Georgia Secretary of State. |
| `status` | The current legal standing of the business, such as 'Active/Compliance'. |
| `formation_date` | The date the entity was formed or registered in Georgia, formatted as YYYY-MM-DD. |
| `jurisdiction` | The home state or country of formation for foreign entities, or the domestic state label. |
| `registered_agent.name` | The legal name of the entity's designated registered agent. |
| `registered_agent.physical_address` | The full street address for service of process on the registered agent. |
| `officers[].name` | The full name of an individual serving as a corporate officer or director. |
| `officers[].title` | The corporate officer role or executive title, such as 'CEO' or 'Secretary'. |
| `last_annual_registration_year` | The four-digit calendar year of the most recent annual registration filing. |

### Notes

- Requires a numeric `business_id` (1 to 12 digits); if you only have a control number, look up the entity first using [georgia-sos/search-businesses](/apis/georgia-sos/search-businesses).
- Submitting an unknown or nonexistent `business_id` produces a not found response rather than an entity record.
- Registry fields that contain placeholder 'NONE' values on the state website are normalized to null in the response.
- Data comes from Georgia Corporations and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/georgia-sos/get-business.json`](../../../catalog/models/georgia-sos/get-business.json) · Store page: https://www.sandbase.ai/model/georgia-sos/get-business
