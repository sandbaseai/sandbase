# SAM.gov Entities Search API: pricing, parameters and code examples

`sam-gov/entities-search` · data API · SAM.gov · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Find registrants by name, NAICS or state; use entities_get when you already have a UEI or CAGE.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sam-gov/entities-search"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sam-gov/entities-search', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sam-gov/entities-search", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sam-gov/entities-search", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/sam-gov/entities-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `city` | string |  | Physical-address city.  |
| `page` | number |  | 0-based page (default 0); page * size may not exceed 10,000.  |
| `size` | number |  | Records per page, 1 to 10 (SAM.gov's hard limit; default 10).  |
| `state` | string |  | Physical-address state or province code (VA, CA ...). Pattern: ^[A-Za-z]{2}$.  |
| `uei_sam` | string |  | Twelve-character Unique Entity ID. Pattern: ^[A-Za-z0-9]{12}$.  |
| `cage_code` | string |  | Five-character CAGE code. Pattern: ^[A-Za-z0-9]{5}$.  |
| `naics_code` | string |  | Any NAICS code on the registration. Pattern: ^[0-9]{6}$.  |
| `primary_naics` | string |  | Six-digit primary NAICS code. Pattern: ^[0-9]{6}$.  |
| `legal_business_name` | string |  | Legal business name (SAM.gov matches on the name text).  |
| `registration_status` | string |  | A (active, default) or E (expired).  |

## Details

The SAM.gov Entities Search API retrieves official entity registration records from SAM.gov, including UEI, CAGE codes, business types, NAICS codes, and physical locations. It accepts queries based on business name, industry classification codes, location details, CAGE, or UEI. When an exact UEI or CAGE is already known, use [sam-gov/entities-get](/apis/sam-gov/entities-get) instead.

### Use cases

- Locate active federal contractors operating in a specific state and city.
- Search for registered vendors assigned to a specific six-digit primary NAICS code.
- Look up a business by legal name to discover its Unique Entity Identifier (UEI) and CAGE code.
- Identify certified Small Disadvantaged Businesses or Women-Owned Small Businesses qualified for federal awards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sam-gov/entities-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"legal_business_name": "moserworks"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cage_code` | string | No | Five-character CAGE code. Pattern: ^[A-Za-z0-9]{5}$. |
| `city` | string | No | Physical-address city. |
| `legal_business_name` | string | No | Legal business name (SAM.gov matches on the name text). |
| `naics_code` | string | No | Any NAICS code on the registration. Pattern: ^[0-9]{6}$. |
| `page` | number | No | 0-based page (default 0); page * size may not exceed 10,000. |
| `primary_naics` | string | No | Six-digit primary NAICS code. Pattern: ^[0-9]{6}$. |
| `registration_status` | string | No | A (active, default) or E (expired). |
| `size` | number | No | Records per page, 1 to 10 (SAM.gov's hard limit; default 10). |
| `state` | string | No | Physical-address state or province code (VA, CA ...). Pattern: ^[A-Za-z]{2}$. |
| `uei_sam` | string | No | Twelve-character Unique Entity ID. Pattern: ^[A-Za-z0-9]{12}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 1,
  "has_more": false,
  "next_page": null,
  "page": 0,
  "publication_id": "entity-information/v4:2026-12-14",
  "query": {
    "cage_code": null,
    "city": null,
    "legal_business_name": "moserworks",
    "naics_code": null,
    "primary_naics": null,
    "registration_status": "A",
    "state": null,
    "uei_sam": null
  },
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
      "publication_id": "entity-information/v4:2026-12-14",
      "purpose_of_registration_code": "Z2",
      "purpose_of_registration_desc": "All Awards",
      "registration_date": "2025-01-20",
      "registration_expiration_date": "2027-01-07",
      "registration_status": "Active",
      "retrieved_at": "2026-12-14T15:30:59Z",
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
  "result_cap": 10000,
  "retrieved_at": "2026-12-14T15:30:59Z",
  "size": 10,
  "source_url": "https://sam.gov/api/prod/entity-information/v4/entities?legalBusinessName=moserworks&registrationStatus=A&includeSections=entityRegistration,coreData,asserti...",
  "total_records": 1
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of entity records returned in the current response page. |
| `total_records` | The total number of entity records matching the search criteria across all pages. |
| `records[].uei_sam` | The 12-character alphanumeric Unique Entity Identifier assigned to the business by SAM.gov. |
| `records[].cage_code` | The five-character Commercial and Government Entity code assigned by the Defense Logistics Agency. |
| `records[].legal_business_name` | The official registered legal business name of the entity. |
| `records[].registration_status` | The current status of the registration, such as 'Active' or 'Expired'. |
| `records[].registration_expiration_date` | The expiration date of the current registration formatted as YYYY-MM-DD. |
| `records[].primary_naics` | The six-digit primary North American Industry Classification System code. |
| `records[].exclusion_status_flag` | A single-letter indicator ('Y' or 'N') stating whether the entity has an active exclusion record. |
| `records[].physical_address.state_or_province_code` | The two-letter postal abbreviation for the entity's physical state or province. |

### Notes

- Results are paginated using 0-based indexing (`page`) with a maximum page `size` of 10 records.
- Queries have a hard cap: `page * size` cannot exceed 10,000 records.
- Public point-of-contact objects (`government_business_poc`, `electronic_business_poc`) include names and addresses, but exclude email addresses and phone numbers.
- If you have an exact entity identifier, lookups can be run directly using [sam-gov/entities-get](/apis/sam-gov/entities-get).
- Data comes from SAM.gov and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sam-gov/entities-search.json`](../../../catalog/models/sam-gov/entities-search.json) · Store page: https://www.sandbase.ai/model/sam-gov/entities-search
