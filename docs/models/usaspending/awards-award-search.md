# USAspending Awards Award Search API: pricing, parameters and code examples

`usaspending/awards-award-search` · data API · USAspending · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Search US federal contract awards and other USAspending prime awards (who won a federal contract, tender or RFP, for how much and from which agency) by keyword, awarding or funding agency, recipient name or UEI,…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "usaspending/awards-award-search", "award_type_codes": ["A", "B", "C", "D"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('usaspending/awards-award-search', {'award_type_codes': ['A', 'B', 'C', 'D']})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("usaspending/awards-award-search", {
  "award_type_codes": [
    "A",
    "B",
    "C",
    "D"
  ]
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "usaspending/awards-award-search", sandbase.Params{
	"award_type_codes": []any{"A", "B", "C", "D"},
})
```

Same call via the path form: `POST /v1/api/usaspending/awards-award-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Result order. For loans amount_* sorts by Loan Value and start_date_* by Issued Date; end_date_* is rejected for loans.  |
| `cursor` | string |  | next_cursor from the previous page; bound to identical filters, sort and page_size. Depth is capped at 500 pages.  |
| `agencies` | array |  | Agencies.  |
| `keywords` | array |  | Free-text terms matched against award descriptions, recipient names and ids (OR).  |
| `page_size` | number |  | Rows per page. Default 20. A value above 25 is reduced to 25, and a time window longer than 5 years is reduced to 10. The response warning names the cap.  |
| `psc_codes` | array |  | Contracts/IDVs only.  |
| `naics_codes` | array |  | Contracts/IDVs only; 2, 4 or 6 digit NAICS codes (sector, industry group or national industry). USAspending rejects other lengths.  |
| `time_period` | array |  | Action-date windows (OR). start_date >= 2007-10-01. Omitted means the current federal fiscal year (October 1 through September 30). FY2026 is 2025-10-01..2026-09-30.  |
| `award_amounts` | array |  | USD whole-dollar integer ranges (OR) on the award total; accepts lower/upper or lower_bound/upper_bound as whole-dollar integers or integer strings, at least one bound each.  |
| `award_type_codes` | array | yes | Required. One family only: contracts A (BPA call), B (buy order), C (delivery order), D (definitive contract); IDVs IDV_A..IDV_E; grants 02 block, 03 formula, 04 project, 05 cooperative agreement; direct payments 06,…  |
| `recipient_location` | object |  | Where the recipient is located. country defaults to USA when a US state, ZIP, or city is present. Any key other than the aliases below is rejected by name.  |
| `place_of_performance` | object |  | Where the award is performed. country defaults to USA when a US state, ZIP, or city is present. Any key other than the aliases below is rejected by name.  |
| `recipient_search_text` | array |  | Recipient name, UEI or DUNS text (or up to 10 OR terms, at most 35 total words). Spaced `&` and `AND` automatically search both spellings when within the term and word budget.  |

## Details

This API retrieves summary records of United States federal prime awards, including contracts, IDVs, grants, loans, and direct payments. Searches require an award family via `award_type_codes` and support filtering by agency, recipient, location, dates, NAICS, PSC, or keyword. It returns one page of summary data along with a cursor to fetch the next set of records.

### Use cases

- Identify companies winning federal defense or energy contracts within a specific fiscal year.
- Monitor grant or contract allocations awarded to recipients in a particular state or ZIP code.
- Screen federal procurement spending by industry classification using 2-, 4-, or 6-digit NAICS codes.
- Filter large federal awards by obligation amounts to track top prime contractors across agencies.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/usaspending/awards-award-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"award_type_codes": ["A", "B", "C", "D"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `agencies` | array<string> | No | Agencies. |
| `award_amounts` | array<string> | No | USD whole-dollar integer ranges (OR) on the award total; accepts lower/upper or lower_bound/upper_bound as whole-dollar integers or integer strings, at least one bound each. |
| `award_type_codes` | array<string> | Yes | Required. One family only: contracts A (BPA call), B (buy order), C (delivery order), D (definitive contract); IDVs IDV_A..IDV_E; grants 02 block, 03 formula, 04 project, 05 cooperative agreement; direct payments 06, 10; loans 07 direct, 08 guaranteed; other 09 insurance, 11 other, -1. |
| `cursor` | string | No | next_cursor from the previous page; bound to identical filters, sort and page_size. Depth is capped at 500 pages. |
| `keywords` | array<string> | No | Free-text terms matched against award descriptions, recipient names and ids (OR). |
| `naics_codes` | array<string> | No | Contracts/IDVs only; 2, 4 or 6 digit NAICS codes (sector, industry group or national industry). USAspending rejects other lengths. |
| `page_size` | number | No | Rows per page. Default 20. A value above 25 is reduced to 25, and a time window longer than 5 years is reduced to 10. The response warning names the cap. |
| `place_of_performance` | object | No | Where the award is performed. country defaults to USA when a US state, ZIP, or city is present. Any key other than the aliases below is rejected by name. |
| `psc_codes` | array<string> | No | Contracts/IDVs only. |
| `recipient_location` | object | No | Where the recipient is located. country defaults to USA when a US state, ZIP, or city is present. Any key other than the aliases below is rejected by name. |
| `recipient_search_text` | array<string> | No | Recipient name, UEI or DUNS text (or up to 10 OR terms, at most 35 total words). Spaced `&` and `AND` automatically search both spellings when within the term and word budget. |
| `sort` | string | No | Result order. For loans amount_* sorts by Loan Value and start_date_* by Issued Date; end_date_* is rejected for loans. |
| `time_period` | array<string> | No | Action-date windows (OR). start_date >= 2007-10-01. Omitted means the current federal fiscal year (October 1 through September 30). FY2026 is 2025-10-01..2026-09-30. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "award_type_codes": [
    "A"
  ],
  "category": "contract",
  "complete": true,
  "next_cursor": "v1:2:7d85b611706997b3",
  "page": {
    "max_pages": 500,
    "number": 1,
    "size": 20
  },
  "records": [
    {
      "amount_unit": {
        "basis": "nominal dollars as reported to USAspending; award-level totals sum every transaction to date",
        "currency": "USD",
        "scale": "1"
      },
      "award_type": "DEFINITIVE CONTRACT",
      "award_type_code": null,
      "awarding_agency": {
        "office": null,
        "subtier": "Department of Energy",
        "subtier_code": null,
        "toptier": "Department of Energy",
        "toptier_code": null
      },
      "base_and_all_options": null,
      "base_exercised_options": null,
      "category": "contract",
      "cfda": null,
      "cfda_number": null,
      "date_signed": "2016-12-16",
      "def_codes": [
        "AAA"
      ],
      "description": "IGF::CL,CT::IGF CONTRACT AWARD DE-NA0003525 TO THE NATIONAL TECHNOLOGY&ENGINEERING SOLUTIONS OF SANDIA, LLC (NTESS) FOR THE MANAGEMENT AND OPERATION OF THE D...",
      "detail_level": "summary",
      "fain": null,
      "funding_agency": {
        "office": null,
        "subtier": "Department of the Air Force",
        "subtier_code": null,
        "toptier": "Department of Defense",
        "toptier_code": null
      },
      "generated_unique_award_id": "CONT_AWD_DENA0003525_8900_-NONE-_-NONE-",
      "internal_id": "129074001",
      "last_modified_date": "2026-12-11 09:29:47",
      "loan_face_value": null,
      "loan_subsidy_cost": null,
      "naics": {
        "code": "561210",
        "description": "FACILITIES SUPPORT SERVICES"
      },
      "observed_at_ms": 1797262504271,
      "parent_award": null,
      "period_of_performance": {
        "current_end": "2027-04-30",
        "last_date_to_order": null,
        "potential_end": null,
        "start": "2017-01-18"
      },
      "piid": "DENA0003525",
      "place_of_performance": {
        "city_code": null,
        "city_name": null,
        "congressional_code": null,
        "country_code": "USA",
        "county_code": null,
        "state_code": "NM",
        "zip5": "87185"
      },
      "psc": {
        "code": "M1JZ",
        "description": "OPERATION OF MISCELLANEOUS BUILDINGS"
      },
      "recipient": {
        "business_categories": null,
        "duns": null,
        "location": null,
        "name": "NATIONAL TECHNOLOGY & ENGINEERING SOLUTIONS OF SANDIA, LLC",
        "parent_name": null,
        "parent_recipient_id": null,
        "parent_uei": null,
        "recipient_id": "b52d549e-73f7-a818-8c63-4a75904c9df5-C",
        "uei": "LUJEPCRRT377"
      },
      "source_url": "https://www.usaspending.gov/award/CONT_AWD_DENA0003525_8900_-NONE-_-NONE-",
      "source_vintage": "2026-12-14",
      "subaward_count": null,
      "total_obligation": "44431535000.68",
      "total_outlays": "27720797189.94",
      "total_subaward_amount": null,
      "uri": null
    }
  ],
  "retrieved_at": "2026-12-14T15:35:04Z",
  "schema_version": "1.0.0",
  "sort": "amount_desc",
  "source_request": {
    "fields": [
      "Award ID"
    ],
    "filters": {
      "award_type_codes": [
        "A"
      ],
      "time_period": [
        {
          "end_date": "2027-09-30",
          "start_date": "2026-10-01"
        }
      ]
    },
    "limit": 20,
    "order": "desc",
    "page": 1,
    "sort": "Award Amount",
    "subawards": false
  },
  "source_updated_at": "2026-12-14",
  "source_url": "https://api.usaspending.gov/api/v2/search/spending_by_award/",
  "units": {
    "basis": "nominal dollars as published by USAspending",
    "currency": "USD",
    "scale": "1"
  },
  "upstream_requests": 2,
  "warnings": [
    "time_period was omitted; searching the current federal fiscal year 2026-10-01 through 2027-09-30. Pass time_period for another window."
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `records[].generated_unique_award_id` | The unique federal identifier for the award, used to reference the specific award across USAspending datasets. |
| `records[].total_obligation` | The cumulative obligated dollar amount for the award to date, reported in nominal USD as a string. |
| `records[].total_outlays` | The total amount paid out from the obligated funds for the award in nominal USD. |
| `records[].recipient.name` | The legal business name of the prime recipient entity that received the award. |
| `records[].recipient.uei` | The 12-character alphanumeric Unique Entity Identifier (SAM.gov UEI) of the recipient. |
| `records[].awarding_agency.toptier` | The top-tier federal department or agency that authorized and made the award. |
| `records[].place_of_performance.state_code` | The two-letter US postal state code where the primary work for the award is executed. |
| `records[].period_of_performance.current_end` | The scheduled completion or expiration date for the active award period in YYYY-MM-DD format. |
| `records[].naics.code` | The North American Industry Classification System code representing the primary industry of the work. |
| `next_cursor` | An opaque pagination token passed in subsequent requests to retrieve the next page of records. |

### Notes

- `award_type_codes` is required and restricts each request to a single award family, such as contracts (`["A", "B", "C", "D"]`), IDVs, or grants.
- If `time_period` is omitted, the API defaults to the current federal fiscal year (October 1 to September 30), with earliest data available starting 2007-10-01.
- Page size defaults to 20, caps at 25 normally, and is capped at 10 if the queried time range exceeds 5 years; deep pagination stops at 500 pages.
- To retrieve the comprehensive detailed profile using `generated_unique_award_id`, query [usaspending/awards-award](/apis/usaspending/awards-award).
- Data comes from USAspending and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/usaspending/awards-award-search.json`](../../../catalog/models/usaspending/awards-award-search.json) · Store page: https://www.sandbase.ai/model/usaspending/awards-award-search
