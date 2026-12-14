# SAM.gov Entities Changes API: pricing, parameters and code examples

`sam-gov/entities-changes` · data API · SAM.gov · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Collect registrations updated since the last run.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sam-gov/entities-changes", "updated_from": "2026-10-15", "updated_to": "2026-10-16"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sam-gov/entities-changes', {'updated_from': '2026-10-15', 'updated_to': '2026-10-16'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sam-gov/entities-changes", {
  "updated_from": "2026-10-15",
  "updated_to": "2026-10-16"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sam-gov/entities-changes", sandbase.Params{
	"updated_from": "2026-10-15",
	"updated_to": "2026-10-16",
})
```

Same call via the path form: `POST /v1/api/sam-gov/entities-changes` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | 0-based page (default 0); page * size may not exceed 10,000.  |
| `size` | number |  | Records per page, 1 to 10 (SAM.gov's hard limit; default 10).  |
| `state` | string |  | Physical-address state code, to split a window above 10,000 records. Pattern: ^[A-Za-z]{2}$.  |
| `updated_to` | string | yes | Last day of the window, YYYY-MM-DD (inclusive). Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `updated_from` | string | yes | First day of the window, YYYY-MM-DD (inclusive). Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `registration_status` | string |  | A (active) or E (expired); default both.  |

## Details

This endpoint returns SAM.gov entity registrations that were modified within a specified date range. It requires start and end dates formatted as YYYY-MM-DD, with optional filters for registration status and physical state. Each response page contains up to 10 full entity records matching the output structure of [sam-gov/entities-search](/apis/sam-gov/entities-search).

### Use cases

- Synchronize local vendor databases with updates made in SAM.gov since a previous sync run.
- Track status changes and active renewals for federal contractor registrations over the previous day.
- Monitor recently updated small business and socioeconomic certifications within a target state.
- Detect newly deactivated or expired federal registrations across defined date intervals.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sam-gov/entities-changes" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"updated_from": "2026-10-15", "updated_to": "2026-10-16"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page` | number | No | 0-based page (default 0); page * size may not exceed 10,000. |
| `registration_status` | string | No | A (active) or E (expired); default both. |
| `size` | number | No | Records per page, 1 to 10 (SAM.gov's hard limit; default 10). |
| `state` | string | No | Physical-address state code, to split a window above 10,000 records. Pattern: ^[A-Za-z]{2}$. |
| `updated_from` | string | Yes | First day of the window, YYYY-MM-DD (inclusive). Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `updated_to` | string | Yes | Last day of the window, YYYY-MM-DD (inclusive). Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 10,
  "has_more": true,
  "next_page": 1,
  "page": 0,
  "publication_id": "entity-information/v4:2026-12-13",
  "query": {
    "registration_status": null,
    "state": null,
    "updated_from": "2026-10-15",
    "updated_to": "2026-10-16"
  },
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
      "publication_id": "entity-information/v4:2026-12-13",
      "purpose_of_registration_code": "Z2",
      "purpose_of_registration_desc": "All Awards",
      "registration_date": "2023-02-17",
      "registration_expiration_date": "2025-08-26",
      "registration_status": "Inactive",
      "retrieved_at": "2026-12-13T08:30:05Z",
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
  "result_cap": 10000,
  "retrieved_at": "2026-12-13T08:30:05Z",
  "size": 10,
  "source_url": "https://sam.gov/api/prod/entity-information/v4/entities?updateDate=%5B10/15/2026,10/16/2026%5D&includeSections=entityRegistration,coreData,assertions,pointsO...",
  "total_records": 8246
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of entity records returned in the current response page. |
| `has_more` | A boolean indicating whether additional records exist beyond the current page. |
| `next_page` | The 0-based index of the subsequent page, or null if no further pages exist. |
| `records[].uei_sam` | The 12-character alphanumeric Unique Entity Identifier assigned to the organization. |
| `records[].last_update_date` | The date when the entity record was last modified, formatted as YYYY-MM-DD. |
| `records[].registration_status` | The current SAM.gov registration status of the entity, such as Active or Inactive. |
| `records[].cage_code` | The 5-character Commercial and Government Entity code assigned to the organization, or null if absent. |
| `records[].legal_business_name` | The registered legal name of the business or entity. |
| `records[].naics_list[].code` | The numeric North American Industry Classification System industry code for the entity. |
| `records[].electronic_business_poc.city` | The city of the designated electronic business point of contact. |

### Notes

- Date parameters `updated_from` and `updated_to` are inclusive and must use the YYYY-MM-DD format.
- Pagination uses 0-based indexing with a maximum `size` of 10 records per page, and the offset (`page` * `size`) cannot exceed 10,000.
- Queries spanning windows with more than 10,000 records must be narrowed using the two-letter `state` parameter or `registration_status` ('A' for active, 'E' for expired).
- To retrieve a single organization's full record by its identifier instead of polling changes, use [sam-gov/entities-get](/apis/sam-gov/entities-get).
- Data comes from SAM.gov and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sam-gov/entities-changes.json`](../../../catalog/models/sam-gov/entities-changes.json) · Store page: https://www.sandbase.ai/model/sam-gov/entities-changes
