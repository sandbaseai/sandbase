# SAM.gov Entities Get API: pricing, parameters and code examples

`sam-gov/entities-get` · data API · SAM.gov · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

You have UEIs or CAGE codes and want the registration records.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sam-gov/entities-get"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sam-gov/entities-get', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sam-gov/entities-get", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sam-gov/entities-get", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/sam-gov/entities-get` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `uei_sam` | array |  | One to ten UEIs.  |
| `cage_code` | array |  | One to ten CAGE codes.  |

## Details

This endpoint returns public SAM.gov registration records for one to ten entities identified by their Unique Entity Identifier (UEI) or CAGE code. Each record includes registration details, core organizational data, industry classifications, and public points of contact. Input either an array of UEIs or an array of CAGE codes to retrieve the matching profiles.

### Use cases

- Verify the active registration status and expiration date of a federal contractor before award.
- Retrieve NAICS and PSC codes to confirm an entity's qualifying industry classifications.
- Check an organization's exclusion status flag to detect active debarments.
- Extract designated government and electronic business points of contact for vendor communications.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sam-gov/entities-get" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"uei_sam": ["S875K1JE3FJ5"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cage_code` | array<string> | No | One to ten CAGE codes. |
| `uei_sam` | array<string> | No | One to ten UEIs. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "by": "uei_sam",
  "count": 1,
  "not_found": [],
  "publication_id": "entity-information/v4:2026-12-14",
  "records": [
    {
      "activation_date": "2024-08-29",
      "business_types": [
        {
          "code": "F",
          "description": "Business or Organization"
        }
      ],
      "cage_code": "9JFF6",
      "congressional_district": "03",
      "country_of_incorporation_code": "USA",
      "dba_name": null,
      "electronic_business_poc": {
        "address_line1": "3417 Keston Rd",
        "address_line2": null,
        "city": "Gwynn Oak",
        "country_code": "USA",
        "first_name": "Yolanda",
        "last_name": "Crenshaw",
        "middle_initial": "D",
        "state_or_province_code": "MD",
        "title": "Member",
        "zip_code": "21207",
        "zip_code_plus4": null
      },
      "entity_division_name": null,
      "entity_start_date": "2020-08-10",
      "entity_structure_code": "2L",
      "entity_structure_desc": "Corporate Entity (Not Tax Exempt)",
      "entity_type_desc": "Business or Organization",
      "entity_url": null,
      "exclusion_status_flag": "N",
      "exclusion_url": null,
      "fiscal_year_end_close_date": "12/31",
      "government_business_poc": {
        "address_line1": "3417 Keston Rd",
        "address_line2": null,
        "city": "Gwynn Oak",
        "country_code": "USA",
        "first_name": "Yolanda",
        "last_name": "Crenshaw",
        "middle_initial": "D",
        "state_or_province_code": "MD",
        "title": "Member",
        "zip_code": "21207",
        "zip_code_plus4": null
      },
      "last_update_date": "2026-10-16",
      "legal_business_name": "LEGACY PREMIER PROPERTIES LLC",
      "mailing_address": {
        "address_line1": "200 HIGH ST STE 500",
        "address_line2": null,
        "city": "PORTSMOUTH",
        "country_code": "USA",
        "state_or_province_code": "VA",
        "zip_code": "23704",
        "zip_code_plus4": "3703"
      },
      "naics_list": [
        {
          "code": "445132",
          "description": "Vending Machine Operators ",
          "naics_exception": null,
          "sba_small_business": "Y"
        }
      ],
      "organization_structure_desc": "Limited Liability Company",
      "physical_address": {
        "address_line1": "200 HIGH ST STE 500",
        "address_line2": null,
        "city": "PORTSMOUTH",
        "country_code": "USA",
        "state_or_province_code": "VA",
        "zip_code": "23704",
        "zip_code_plus4": "3703"
      },
      "primary_naics": "325620",
      "profit_structure_desc": "For Profit Organization",
      "psc_list": [
        {
          "code": "3550",
          "description": "VENDING AND COIN OPERATED MACHINES"
        }
      ],
      "publication_id": "entity-information/v4:2026-12-14",
      "purpose_of_registration_code": "Z2",
      "purpose_of_registration_desc": "All Awards",
      "registration_date": "2023-02-17",
      "registration_expiration_date": "2025-08-26",
      "registration_status": "Inactive",
      "retrieved_at": "2026-12-14T09:13:14Z",
      "sba_business_types": [],
      "sections_present": {
        "assertions": true,
        "core_data": true,
        "points_of_contact": true
      },
      "source_record_id": "S875K1JE3FJ5",
      "source_url": "https://sam.gov/api/prod/entity-information/v4/entities?ueiSAM=S875K1JE3FJ5",
      "state_of_incorporation_code": "VA",
      "submission_date": "2024-08-27",
      "uei_sam": "S875K1JE3FJ5",
      "uei_status": "Active"
    }
  ],
  "requested": [
    "S875K1JE3FJ5"
  ],
  "retrieved_at": "2026-12-14T09:13:14Z",
  "source_url": "https://sam.gov/api/prod/entity-information/v4/entities?ueiSAM=S875K1JE3FJ5&includeSections=entityRegistration,coreData,assertions,pointsOfContact&page=0&siz...",
  "total_records": 1
}
```

### Response fields

| Field | Meaning |
|---|---|
| `records[].uei_sam` | The 12-character alphanumeric Unique Entity Identifier assigned by SAM.gov. |
| `records[].cage_code` | The five-character Commercial and Government Entity code assigned by the Defense Logistics Agency. |
| `records[].legal_business_name` | The official legal name of the registered entity. |
| `records[].registration_status` | The current status of the SAM.gov entity registration, such as Active or Inactive. |
| `records[].registration_expiration_date` | The date when the entity's SAM.gov registration expires, formatted as YYYY-MM-DD. |
| `records[].exclusion_status_flag` | A single-character flag indicating whether the entity has an active exclusion record ('Y' or 'N'). |
| `records[].primary_naics` | The six-digit North American Industry Classification System code designated as the entity's primary business activity. |
| `records[].physical_address.address_line1` | The primary street address of the entity's physical location. |
| `records[].government_business_poc.first_name` | The first name of the designated government business point of contact. |
| `not_found` | An array listing any queried identifiers that did not return a public registration record. |

### Notes

- Requests accept either `uei_sam` or `cage_code` arrays containing between 1 and 10 identifiers per call.
- Identifiers without a public registration appear in the `not_found` list; if none of the requested identifiers exist, the request fails with a not_found error.
- To look up entity identifiers before retrieving full profiles, use [sam-gov/entities-search](/apis/sam-gov/entities-search) or check debarment details via [sam-gov/exclusions-get](/apis/sam-gov/exclusions-get).
- Data comes from SAM.gov and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sam-gov/entities-get.json`](../../../catalog/models/sam-gov/entities-get.json) · Store page: https://www.sandbase.ai/model/sam-gov/entities-get
