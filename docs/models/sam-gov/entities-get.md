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

One to ten SAM.gov entity registrations by UEI or by CAGE code (the public Entity Management API, sections entityRegistration, coreData, assertions and pointsOfContact). Identifiers with no public registration are listed in not_found; when none is found the call fails with not_found.

### When to use

You have UEIs or CAGE codes and want the registration records.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sam-gov/entities-get" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cage_code` | array<string> | No | One to ten CAGE codes. |
| `uei_sam` | array<string> | No | One to ten UEIs. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "by": "uei_sam",
  "count": 1,
  "not_found": [],
  "publication_id": "entity-information/v4:2026-10-18",
  "records": [
    {
      "activation_date": "2026-01-09",
      "business_types": [
        {
          "code": "27",
          "description": "Self Certified Small Disadvantaged Business"
        }
      ],
      "cage_code": "115S3",
      "congressional_district": "07",
      "country_of_incorporation_code": "USA",
      "dba_name": null,
      "electronic_business_poc": {
        "address_line1": "10921 36TH AVE NE",
        "address_line2": null,
        "city": "SEATTLE",
        "country_code": "USA",
        "first_name": "Mary",
        "last_name": "Moser",
        "middle_initial": null,
        "state_or_province_code": "WA",
        "title": null,
        "zip_code": "98125",
        "zip_code_plus4": null
      },
      "entity_division_name": null,
      "entity_start_date": "2021-04-01",
      "entity_structure_code": "2J",
      "entity_structure_desc": "Sole Proprietorship",
      "entity_type_desc": "Business or Organization",
      "entity_url": null,
      "exclusion_status_flag": "N",
      "exclusion_url": null,
      "fiscal_year_end_close_date": "12/31",
      "government_business_poc": {
        "address_line1": "10921 36TH AVE NE",
        "address_line2": null,
        "city": "SEATTLE",
        "country_code": "USA",
        "first_name": "Mary",
        "last_name": "Moser",
        "middle_initial": null,
        "state_or_province_code": "WA",
        "title": null,
        "zip_code": "98125",
        "zip_code_plus4": null
      },
      "last_update_date": "2026-01-09",
      "legal_business_name": "MOSERWORKS LLC",
      "mailing_address": {
        "address_line1": "10921 36TH AVE NE",
        "address_line2": null,
        "city": "SEATTLE",
        "country_code": "USA",
        "state_or_province_code": "WA",
        "zip_code": "98125",
        "zip_code_plus4": "7905"
      },
      "naics_list": [
        {
          "code": "541990",
          "description": "All Other Professional, Scientific, and Technical Services",
          "naics_exception": null,
          "sba_small_business": "Y"
        }
      ],
      "organization_structure_desc": null,
      "physical_address": {
        "address_line1": "10921 36TH AVE NE",
        "address_line2": null,
        "city": "SEATTLE",
        "country_code": "USA",
        "state_or_province_code": "WA",
        "zip_code": "98125",
        "zip_code_plus4": "7905"
      },
      "primary_naics": "541990",
      "profit_structure_desc": "For Profit Organization",
      "psc_list": [],
      "publication_id": "entity-information/v4:2026-10-18",
      "purpose_of_registration_code": "Z2",
      "purpose_of_registration_desc": "All Awards",
      "registration_date": "2025-01-20",
      "registration_expiration_date": "2027-01-07",
      "registration_status": "Active",
      "retrieved_at": "2026-10-18T22:34:45Z",
      "sba_business_types": [],
      "sections_present": {
        "assertions": true,
        "core_data": true,
        "points_of_contact": true
      },
      "source_record_id": "WM1KQNQGV7M9",
      "source_url": "https://sam.gov/api/prod/entity-information/v4/entities?ueiSAM=WM1KQNQGV7M9",
      "state_of_incorporation_code": "WA",
      "submission_date": "2026-01-07",
      "uei_sam": "WM1KQNQGV7M9",
      "uei_status": "Active"
    }
  ],
  "requested": [
    "WM1KQNQGV7M9"
  ],
  "retrieved_at": "2026-10-18T22:34:45Z",
  "source_url": "https://sam.gov/api/prod/entity-information/v4/entities?ueiSAM=WM1KQNQGV7M9&includeSections=entityRegistration,coreData,assertions,pointsOfContact&page=0&siz...",
  "total_records": 1
}
```

### Notes

- Data comes from SAM.gov and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sam-gov/entities-get.json`](../../../catalog/models/sam-gov/entities-get.json) · Store page: https://www.sandbase.ai/model/sam-gov/entities-get
