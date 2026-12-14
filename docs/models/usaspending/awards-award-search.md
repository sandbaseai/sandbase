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
  -d '{"model": "usaspending/awards-award-search", "award_type_codes": ["[\"A\"]"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('usaspending/awards-award-search', {'award_type_codes': ['["A"]']})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("usaspending/awards-award-search", {
  "award_type_codes": [
    "[\"A\"]"
  ]
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "usaspending/awards-award-search", sandbase.Params{
	"award_type_codes": []any{"[\"A\"]"},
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

Search US federal contract awards and other USAspending prime awards (who won a federal contract, tender or RFP, for how much and from which agency) by keyword, awarding or funding agency, recipient name or UEI, recipient location, action-date window, place of performance, NAICS, PSC and award amount within one award family (contracts, IDVs, grants, loans, direct payments or other). One page (default 20, capped at 25, or at 10 when a time window is longer than 5 years) of summary award records with an opaque cursor for the next page. An omitted time_period is the current federal fiscal year. place_of_performance and recipient_location accept state, state_code, city, zip and county, and default country to USA when a US state, ZIP or city is given. Add `award` for the full record.

### When to use

Search US federal contract awards and other USAspending prime awards (who won a federal contract, tender or RFP, for how much and from which agency) by keyword, awarding or funding agency, recipient name or UEI, recipient location, action-date window, place of performance, NAICS, PSC and award amount within one award family (contracts, IDVs, grants, loans, direct payments or other). One page (default 20, capped at 25, or at 10 when a time window is longer than 5 years) of summary award records with an opaque cursor for the next page. An omitted time_period is the current federal fiscal year. place_of_performance and recipient_location accept state, state_code, city, zip and county, and default country to USA when a US state, ZIP or city is given. Add `award` for the full record.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/usaspending/awards-award-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"award_type_codes": ["[\"A\"]"]}'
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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "award_type_codes": [
    "A"
  ],
  "category": "contract",
  "complete": true,
  "next_cursor": "v1:2:dc75022b9a379b5b",
  "page": {
    "max_pages": 500,
    "number": 1,
    "size": 2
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
      "date_signed": "1993-10-15",
      "def_codes": [
        "Q"
      ],
      "description": null,
      "detail_level": "summary",
      "fain": null,
      "funding_agency": {
        "office": null,
        "subtier": "Department of Energy",
        "subtier_code": null,
        "toptier": "Department of Energy",
        "toptier_code": null
      },
      "generated_unique_award_id": "CONT_AWD_DEAC0494AL85000_8900_-NONE-_-NONE-",
      "internal_id": "295476065",
      "last_modified_date": "2026-07-07 17:57:06",
      "loan_face_value": null,
      "loan_subsidy_cost": null,
      "naics": {
        "code": "561210",
        "description": "FACILITIES SUPPORT SERVICES"
      },
      "observed_at_ms": 1789444592871,
      "parent_award": null,
      "period_of_performance": {
        "current_end": "2017-04-30",
        "last_date_to_order": null,
        "potential_end": null,
        "start": "1993-10-15"
      },
      "piid": "DEAC0494AL85000",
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
        "code": "M181",
        "description": "OPER OF GOVT R&D GOCO FACILITIES"
      },
      "recipient": {
        "business_categories": null,
        "duns": null,
        "location": null,
        "name": "LOCKHEED MARTIN CORP",
        "parent_name": null,
        "parent_recipient_id": null,
        "parent_uei": null,
        "recipient_id": "6e7a895c-aa57-8600-2a8a-4e237f6213f6-C",
        "uei": "FYHNA5WC8XD7"
      },
      "source_url": "https://www.usaspending.gov/award/CONT_AWD_DEAC0494AL85000_8900_-NONE-_-NONE-",
      "source_vintage": "2026-09-14",
      "subaward_count": null,
      "total_obligation": "48063737196.35",
      "total_outlays": "-4166130.71",
      "total_subaward_amount": null,
      "uri": null
    }
  ],
  "retrieved_at": "2026-09-15T03:56:32Z",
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
      "recipient_search_text": [
        "LOCKHEED MARTIN"
      ],
      "time_period": [
        {
          "end_date": "2025-09-30",
          "start_date": "2024-10-01"
        }
      ]
    },
    "limit": 2,
    "order": "desc",
    "page": 1,
    "sort": "Award Amount",
    "subawards": false
  },
  "source_updated_at": "2026-09-14",
  "source_url": "https://api.usaspending.gov/api/v2/search/spending_by_award/",
  "units": {
    "basis": "nominal dollars as published by USAspending",
    "currency": "USD",
    "scale": "1"
  },
  "upstream_requests": 2,
  "warnings": []
}
```

### Notes

- Data comes from USAspending and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/usaspending/awards-award-search.json`](../../../catalog/models/usaspending/awards-award-search.json) · Store page: https://www.sandbase.ai/model/usaspending/awards-award-search
