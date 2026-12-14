# FEC Committee Totals API: pricing, parameters and code examples

`fec/committee-totals` · data API · FEC · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

How much a campaign, PAC or party committee raised, spent and has on hand in a cycle.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fec/committee-totals", "committee_id": "C00500843"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fec/committee-totals', {'committee_id': 'C00500843'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fec/committee-totals", {
  "committee_id": "C00500843"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fec/committee-totals", sandbase.Params{
	"committee_id": "C00500843",
})
```

Same call via the path form: `POST /v1/api/fec/committee-totals` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | 1-based page; pass the previous next_page with the same filters.  |
| `cycle` | number |  | Two-year election cycle, named by its even year: 2024 covers 2023-2024.  |
| `per_page` | number |  | Rows per page, 1 to 100.  |
| `committee_id` | string | yes | FEC committee ID, e.g. C00500843. Pattern: ^[Cc][0-9]{8}$.  |

## Details

This API returns financial summary totals aggregated per two-year election cycle for a single Federal Election Commission (FEC) committee. It calculates sums from Form 3, Form 3P, or Form 3X filings, covering receipts, contributions, disbursements, cash on hand, and debts. Requests require a valid FEC committee ID and support optional election cycle and pagination parameters.

### Use cases

- Track the total fundraising and spending totals of a candidate's principal campaign committee over successive election cycles.
- Evaluate the financial strength of a political action committee (PAC) by checking its ending cash on hand and outstanding debts.
- Compare the ratio of itemized versus unitemized small-dollar individual contributions across multiple campaign cycles.
- Retrieve high-level financial benchmarks before looking up itemized expenses in the [fec/disbursements](/apis/fec/disbursements) endpoint.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fec/committee-totals" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"committee_id": "C00500843"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `committee_id` | string | Yes | FEC committee ID, e.g. C00500843. Pattern: ^[Cc][0-9]{8}$. |
| `cycle` | number | No | Two-year election cycle, named by its even year: 2024 covers 2023-2024. |
| `page` | number | No | 1-based page; pass the previous next_page with the same filters. |
| `per_page` | number | No | Rows per page, 1 to 100. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count_is_exact": true,
  "next_page": null,
  "observed_at_ms": 1797128239306,
  "page": 1,
  "per_page": 10,
  "records": [
    {
      "all_other_loans": 0,
      "candidate_contribution": 0,
      "cash_on_hand_beginning_period": 3450046.67,
      "committee_designation": "P",
      "committee_designation_full": "Principal campaign committee",
      "committee_id": "C00500843",
      "committee_name": "WARREN FOR SENATE, INC.",
      "committee_state": "MA",
      "committee_type": "S",
      "committee_type_full": "Senate",
      "contribution_refunds": 36068.43,
      "contributions": 4795772.73,
      "coverage_end_date": "2026-09-30T00:00:00",
      "coverage_start_date": "2025-01-01T00:00:00",
      "cycle": 2026,
      "disbursements": 5387108.74,
      "filing_frequency": "Q",
      "filing_frequency_full": "Quarterly filer",
      "first_f1_date": "2011-08-18",
      "first_file_date": "2011-08-18",
      "individual_contributions": 4770772.73,
      "individual_itemized_contributions": 1679436.15,
      "individual_unitemized_contributions": 3091336.58,
      "last_beginning_image_number": "202611199945469327",
      "last_cash_on_hand_end_period": 3028669.03,
      "last_debts_owed_by_committee": 0,
      "last_debts_owed_to_committee": 0,
      "last_report_type_full": "OCTOBER QUARTERLY",
      "last_report_year": 2026,
      "loan_repayments": 0,
      "loan_repayments_candidate_loans": 0,
      "loan_repayments_other_loans": 0,
      "loans": 0,
      "loans_made_by_candidate": 0,
      "net_contributions": 4759704.3,
      "net_operating_expenditures": 3939855.32,
      "offsets_to_operating_expenditures": 4475.43,
      "operating_expenditures": 3944330.75,
      "organization_type": null,
      "organization_type_full": null,
      "other_disbursements": 1406709.56,
      "other_political_committee_contributions": 25000,
      "other_receipts": 58482.94,
      "party_full": "DEMOCRATIC PARTY",
      "political_party_committee_contributions": 0,
      "receipts": 4965731.1,
      "refunded_individual_contributions": 36068.43,
      "refunded_other_political_committee_contributions": 0,
      "refunded_political_party_committee_contributions": 0,
      "transaction_coverage_date": "2026-09-30",
      "transfers_from_other_authorized_committee": 107000,
      "transfers_to_other_authorized_committee": 0,
      "treasurer_name": "EGERMAN, PAUL"
    }
  ],
  "source_url": "https://api.open.fec.gov/v1/committee/C00500843/totals/?sort=-cycle&page=1&per_page=10",
  "total_count": 8,
  "total_pages": 1
}
```

### Response fields

| Field | Meaning |
|---|---|
| `records[].cycle` | The two-year election cycle represented by its ending even year, such as 2024 for the 2023–2024 cycle. |
| `records[].receipts` | Total gross funds received by the committee during the cycle in US dollars. |
| `records[].disbursements` | Total gross funds spent or paid out by the committee during the cycle in US dollars. |
| `records[].contributions` | Total contributions received from all entities including individuals, political committees, and party organizations in US dollars. |
| `records[].individual_itemized_contributions` | Total contributions in US dollars from individuals that meet the FEC threshold for itemization on Schedule A. |
| `records[].individual_unitemized_contributions` | Total small-dollar contributions in US dollars from individuals that fall below the itemization threshold. |
| `records[].last_cash_on_hand_end_period` | Cash on hand balance in US dollars at the close of the most recent report filed in that cycle. |
| `records[].last_debts_owed_by_committee` | Total outstanding debt in US dollars owed by the committee as reported on the most recent filing. |
| `records[].coverage_end_date` | The closing date of the reporting period for the latest filing included in the totals, in ISO 8601 format. |

### Notes

- The committee_id parameter must follow the FEC format consisting of the letter C followed by eight digits (e.g., C00500843).
- Results are ordered with the newest election cycle first.
- Pagination is 1-based using page and per_page (up to 100); next_page provides the integer for the subsequent page or null when on the final page.
- To find the primary committee ID for a specific candidate, query the [fec/committees](/apis/fec/committees) endpoint first.
- Data comes from FEC and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fec/committee-totals.json`](../../../catalog/models/fec/committee-totals.json) · Store page: https://www.sandbase.ai/model/fec/committee-totals
