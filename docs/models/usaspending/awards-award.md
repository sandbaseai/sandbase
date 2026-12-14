# USAspending Awards Award API: pricing, parameters and code examples

`usaspending/awards-award` · data API · USAspending · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

One USAspending prime award by generated_unique_award_id (CONT_AWD_…, CONT_IDV_…, ASST_NON_…, ASST_AGG_…) or numeric internal id: identifiers, type, agencies, recipient with location, obligations and outlays, options,…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "usaspending/awards-award", "award_id": "CONT_IDV_W58RGZ23D0011_9700"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('usaspending/awards-award', {'award_id': 'CONT_IDV_W58RGZ23D0011_9700'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("usaspending/awards-award", {
  "award_id": "CONT_IDV_W58RGZ23D0011_9700"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "usaspending/awards-award", sandbase.Params{
	"award_id": "CONT_IDV_W58RGZ23D0011_9700",
})
```

Same call via the path form: `POST /v1/api/usaspending/awards-award` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `award_id` | string | yes | generated_unique_award_id or internal id.  |

## Details

This API retrieves detailed metadata for a single USAspending prime award record, including contracting agencies, recipient profile, financial totals, performance dates, and industry classifications. It requires an award identifier passed via the `award_id` parameter, accepting either a generated unique award ID or an internal numeric ID.

### Use cases

- Look up contract metadata and obligation totals for a known contract or IDV identifier.
- Retrieve recipient identification details including Unique Entity Identifier (UEI) and address for compliance auditing.
- Examine period of performance start and end dates alongside industry classification codes (NAICS and PSC).
- Inspect subaward summary metrics before retrieving individual subawards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/usaspending/awards-award" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"award_id": "CONT_IDV_W58RGZ23D0011_9700"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `award_id` | string | Yes | generated_unique_award_id or internal id. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "complete": true,
  "next_cursor": null,
  "records": [
    {
      "amount_unit": {
        "basis": "nominal dollars as reported to USAspending; award-level totals sum every transaction to date",
        "currency": "USD",
        "scale": "1"
      },
      "award_type": "INDEFINITE DELIVERY / INDEFINITE QUANTITY",
      "award_type_code": "IDV_B_B",
      "awarding_agency": {
        "office": "W6QK ACC-RSA",
        "subtier": "Department of the Army",
        "subtier_code": "2100",
        "toptier": "Department of Defense",
        "toptier_code": "097"
      },
      "base_and_all_options": "3421663949.78",
      "base_exercised_options": null,
      "category": "idv",
      "cfda": null,
      "cfda_number": null,
      "date_signed": "2022-12-08",
      "def_codes": [],
      "description": "TARGET ACQUISITION DESIGNATION SIGHT / PILOT NIGHT VISION SYSTEM (TADS/PNVS) PRODUCTION FOLLOW-ON",
      "detail_level": "full",
      "fain": null,
      "funding_agency": {
        "office": "W0H9 US ARMY AVN & MISSLES CMD",
        "subtier": "Department of the Army",
        "subtier_code": "2100",
        "toptier": "Department of Defense",
        "toptier_code": "097"
      },
      "generated_unique_award_id": "CONT_IDV_W58RGZ23D0011_9700",
      "internal_id": "189385372",
      "last_modified_date": "2025-09-23",
      "loan_face_value": null,
      "loan_subsidy_cost": null,
      "naics": {
        "code": "336413",
        "description": "OTHER AIRCRAFT PARTS AND AUXILIARY EQUIPMENT MANUFACTURING"
      },
      "observed_at_ms": 1797168232384,
      "parent_award": null,
      "period_of_performance": {
        "current_end": "2027-12-01",
        "last_date_to_order": null,
        "potential_end": null,
        "start": "2022-12-08"
      },
      "piid": "W58RGZ23D0011",
      "place_of_performance": null,
      "psc": {
        "code": "2995",
        "description": "MISCELLANEOUS ENGINE ACCESSORIES, AIRCRAFT"
      },
      "recipient": {
        "business_categories": [
          "Category Business"
        ],
        "duns": null,
        "location": {
          "address_line1": "5600 W SAND LAKE RD",
          "address_line2": "# AP",
          "city_name": "ORLANDO",
          "congressional_code": "10",
          "country_code": "USA",
          "country_name": "UNITED STATES",
          "county_code": "095",
          "county_name": "ORANGE",
          "foreign_postal_code": null,
          "foreign_province": null,
          "state_code": "FL",
          "state_name": "FLORIDA",
          "zip4": "8907",
          "zip5": "32819"
        },
        "name": "LOCKHEED MARTIN CORPORATION",
        "parent_name": "LOCKHEED MARTIN CORP",
        "parent_recipient_id": "b97d19b0-833c-8d8f-3a2c-157d04ea55ef-P",
        "parent_uei": "ZFN2JJXBLZT3",
        "recipient_id": "695d5739-ecc3-8484-ba2b-f9c8b4652a4a-C",
        "uei": "H7PNSVNN5827"
      },
      "source_url": "https://www.usaspending.gov/award/CONT_IDV_W58RGZ23D0011_9700",
      "source_vintage": "2026-12-13",
      "subaward_count": 1,
      "total_obligation": "0.0",
      "total_outlays": null,
      "total_subaward_amount": "6357.0",
      "uri": null
    }
  ],
  "retrieved_at": "2026-12-13T13:23:52Z",
  "schema_version": "1.0.0",
  "source_updated_at": "2026-12-13",
  "source_url": "https://api.usaspending.gov/api/v2/awards/CONT_IDV_W58RGZ23D0011_9700/",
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
| `records[].generated_unique_award_id` | The unique USAspending identifier string representing the prime award, such as 'CONT_IDV_W58RGZ23D0011_9700'. |
| `records[].award_type` | The descriptive award type classification, such as 'INDEFINITE DELIVERY / INDEFINITE QUANTITY'. |
| `records[].awarding_agency.toptier` | The top-level government department or agency responsible for issuing the award. |
| `records[].recipient.name` | The legal name of the entity that received the prime award. |
| `records[].recipient.uei` | The 12-character alphanumeric Unique Entity Identifier (SAM.gov) of the recipient. |
| `records[].total_obligation` | The cumulative obligated dollar amount for the award formatted as a nominal USD numeric string. |
| `records[].base_and_all_options` | The total potential award value including the base contract and all unexercised options, expressed in USD. |
| `records[].period_of_performance.current_end` | The current scheduled completion date for the award in YYYY-MM-DD format. |
| `records[].subaward_count` | The total number of reported subawards linked to this prime award. |
| `records[].naics.code` | The 6-digit North American Industry Classification System code assigned to the award. |

### Notes

- Accepts either a standard USAspending generated prefix ID (such as `CONT_AWD_...`, `CONT_IDV_...`, `ASST_NON_...`, or `ASST_AGG_...`) or an internal numeric ID in `award_id`.
- Financial fields like `total_obligation` and `base_and_all_options` represent cumulative nominal US dollars represented as strings.
- To retrieve the individual subcontracts or grants associated with the award, use the [usaspending/awards-subawards](/apis/usaspending/awards-subawards) API.
- For parent Indefinite Delivery Vehicles (IDVs), child task orders can be retrieved through [usaspending/awards-idv-children](/apis/usaspending/awards-idv-children).
- Data comes from USAspending and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/usaspending/awards-award.json`](../../../catalog/models/usaspending/awards-award.json) · Store page: https://www.sandbase.ai/model/usaspending/awards-award
