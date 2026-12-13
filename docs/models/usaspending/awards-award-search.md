# USAspending Awards Award Search API: pricing, parameters and code examples

`usaspending/awards-award-search` · data API · USAspending · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Search US federal contract awards and other USAspending prime awards (who won a federal contract, tender or RFP, for how much and from which agency) by keyword, awarding or funding agency, recipient name or UEI,…

## Pricing

- **$0.01 per call** (USD)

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

This API searches US federal prime awards, including contracts, grants, loans, and IDVs, returning award summaries matching specific criteria. It requires an award type code from a single award family and accepts filters such as agencies, recipient identifiers, performance locations, NAICS codes, and date ranges. If a time period is omitted, queries default to the current federal fiscal year.

### Use cases

- Find prime contracts awarded by the Department of Defense within a specific fiscal year and dollar range.
- Identify federal grant recipients in a designated city or county matching specific research keywords.
- Track task orders and delivery orders associated with specific North American Industry Classification System (NAICS) codes.
- Monitor competitor win rates and federal contract award values using a recipient's Unique Entity Identifier (UEI).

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "97f18b843d4c2e22ccecbad66e54de35885b7273b66ea08a2e206a13f052c6f5",
      "capability": "awards/award_search",
      "error": {
        "code": "invalid_option",
        "message": "awards/award_search: award_type_codes must be one of A, B, C, D, IDV_A, IDV_B, IDV_B_A, IDV_B_B, IDV_B_C, IDV_C, IDV_D, IDV_E, 02, 03, 04, 05, 06, 07, 08, 09...",
        "status": 400
      },
      "feedbackRef": "a91uul2kYDp",
      "feedbackToken": "v1.WyI5N2YxOGI4NDNkNGMyZTIyY2NlY2JhZDY2ZTU0ZGUzNTg4NWI3MjczYjY2ZWEwOGEyZTIwNmExM2YwNTJjNmY1IiwidXNhc3BlbmRpbmctZ292IiwiYXdhcmRzL2F3YXJkX3NlYXJjaCIsMTc5NzE2OD...",
      "provider": "usaspending-gov"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria` | The list of execution results containing metadata or error responses for the requested capability. |
| `alexandria[].alexandriaId` | A unique tracking string identifying this specific execution or request attempt. |
| `alexandria[].capability` | The name of the targeted endpoint or action, in this case 'awards/award_search'. |
| `alexandria[].error` | An object containing failure details when a query is invalid or cannot be processed. |
| `alexandria[].error.code` | A machine-readable string classifying the failure type, such as 'invalid_option'. |
| `alexandria[].error.message` | A human-readable explanation of why the request failed, including required values or formatting constraints. |
| `alexandria[].error.status` | The HTTP status code corresponding to the error, such as 400 for bad input. |
| `alexandria[].feedbackRef` | A short reference string associated with the execution feedback. |
| `alexandria[].feedbackToken` | A signed token used to submit diagnostic feedback for this query execution. |
| `alexandria[].provider` | The upstream data source providing the information, designated as 'usaspending-gov'. |

### Notes

- All queries require `award_type_codes` containing codes from only a single family (contracts, IDVs, grants, direct payments, loans, or other).
- Results return up to 20 records by default (capped at 25, or 10 for queries spanning more than 5 years); use the opaque `cursor` parameter to traverse up to 500 pages.
- To retrieve the complete details for a discovered award identifier, call the [usaspending/awards-award](/apis/usaspending/awards-award) endpoint.
- Data comes from USAspending and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/usaspending/awards-award-search.json`](../../../catalog/models/usaspending/awards-award-search.json) · Store page: https://www.sandbase.ai/model/usaspending/awards-award-search
