# FEC Filings API: pricing, parameters and code examples

`fec/filings` · data API · FEC · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

List a committee's or candidate's FEC filings, find the latest quarterly report, or get links to the filed documents.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fec/filings"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fec/filings', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fec/filings", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fec/filings", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fec/filings` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | 1-based page; pass the previous next_page with the same filters.  |
| `cycle` | number |  | Two-year election cycle, named by its even year: 2024 covers 2023-2024.  |
| `per_page` | number |  | Rows per page, 1 to 100.  |
| `form_type` | string |  | FEC form, e.g. F3, F3X, F3P, F24, F5, F1, F2, F99. Pattern: ^[A-Za-z0-9]{2,6}$.  |
| `filer_name` | string |  | Filer name search. Pattern: \S.  |
| `most_recent` | boolean |  | Only the latest version of each report (excludes superseded amendments).  |
| `report_type` | string |  | Report code, e.g. Q1, Q2, Q3, YE, M7, 12G, 30G, 48. Pattern: ^[A-Za-z0-9]{1,4}$.  |
| `report_year` | number |  | Report year.  |
| `candidate_id` | string |  | FEC candidate ID, e.g. S2MA00170 (H House, S Senate, P President). Pattern: ^[HSPhsp][0-9A-Za-z]{8}$.  |
| `committee_id` | string |  | FEC committee ID, e.g. C00500843. Pattern: ^[Cc][0-9]{8}$.  |
| `max_receipt_date` | string |  | Latest FEC receipt date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `min_receipt_date` | string |  | Earliest FEC receipt date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |

## Details

Returns financial reports, registration statements, and disclosure filings submitted to the Federal Election Commission, sorted with the newest receipt dates first. It accepts filters such as committee ID, candidate ID, form type, report type, two-year election cycle, and receipt date ranges. Each record includes filing metadata, financial summary amounts, amendment tracking, and links to source files in PDF, HTML, CSV, and FEC formats.

### Use cases

- Retrieve the latest quarterly financial summary filings for a specific campaign committee.
- Track the full amendment history and revisions for an individual FEC report.
- Obtain direct download links to filed PDF, CSV, and raw FEC format report documents.
- Monitor incoming independent-expenditure reports or registration forms filed within a specific date window.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fec/filings" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"committee_id": "C00500843"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `candidate_id` | string | No | FEC candidate ID, e.g. S2MA00170 (H House, S Senate, P President). Pattern: ^[HSPhsp][0-9A-Za-z]{8}$. |
| `committee_id` | string | No | FEC committee ID, e.g. C00500843. Pattern: ^[Cc][0-9]{8}$. |
| `cycle` | number | No | Two-year election cycle, named by its even year: 2024 covers 2023-2024. |
| `filer_name` | string | No | Filer name search. Pattern: \S. |
| `form_type` | string | No | FEC form, e.g. F3, F3X, F3P, F24, F5, F1, F2, F99. Pattern: ^[A-Za-z0-9]{2,6}$. |
| `max_receipt_date` | string | No | Latest FEC receipt date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `min_receipt_date` | string | No | Earliest FEC receipt date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `most_recent` | boolean | No | Only the latest version of each report (excludes superseded amendments). |
| `page` | number | No | 1-based page; pass the previous next_page with the same filters. |
| `per_page` | number | No | Rows per page, 1 to 100. |
| `report_type` | string | No | Report code, e.g. Q1, Q2, Q3, YE, M7, 12G, 30G, 48. Pattern: ^[A-Za-z0-9]{1,4}$. |
| `report_year` | number | No | Report year. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count_is_exact": true,
  "next_page": 2,
  "observed_at_ms": 1797128241449,
  "page": 1,
  "per_page": 10,
  "records": [
    {
      "additional_bank_names": null,
      "amendment_chain": [
        2024347
      ],
      "amendment_indicator": "A",
      "amendment_version": 2,
      "bank_depository_city": null,
      "bank_depository_name": null,
      "bank_depository_state": null,
      "bank_depository_street_1": null,
      "bank_depository_street_2": null,
      "bank_depository_zip": null,
      "beginning_image_number": "202611199945469327",
      "candidate_id": null,
      "candidate_name": null,
      "cash_on_hand_beginning_period": 3754333.02,
      "cash_on_hand_end_period": 3028669.03,
      "committee_id": "C00500843",
      "committee_name": "WARREN FOR SENATE, INC.",
      "committee_type": "S",
      "coverage_end_date": "2026-09-30",
      "coverage_start_date": "2026-07-01",
      "csv_url": "https://docquery.fec.gov/csv/590/2048590.csv",
      "cycle": 2026,
      "debts_owed_by_committee": 0,
      "debts_owed_to_committee": 0,
      "document_description": "OCTOBER QUARTERLY 2026",
      "document_type": null,
      "document_type_full": null,
      "election_year": null,
      "ending_image_number": "202611199945476746",
      "fec_file_id": "FEC-2048590",
      "fec_url": "https://docquery.fec.gov/dcdev/posted/2048590.fec",
      "file_number": 2048590,
      "form_category": "REPORT",
      "form_type": "F3",
      "house_personal_funds": null,
      "html_url": "https://docquery.fec.gov/cgi-bin/forms/C00500843/2048590/",
      "is_amended": false,
      "means_filed": "e-file",
      "most_recent": true,
      "most_recent_file_number": 2048590,
      "net_donations": null,
      "office": "S",
      "opposition_personal_funds": null,
      "pages": 7420,
      "party": null,
      "pdf_url": "https://docquery.fec.gov/pdf/327/202611199945469327/202611199945469327.pdf",
      "previous_file_number": 2043267,
      "primary_general_indicator": "P",
      "receipt_date": "2026-11-19T00:00:00",
      "report_type": "Q3",
      "report_type_full": "OCTOBER QUARTERLY",
      "report_year": 2026,
      "request_type": null,
      "senate_personal_funds": null,
      "state": null,
      "sub_id": "4111920261713351021",
      "total_communication_cost": null,
      "total_disbursements": 1277463.69,
      "total_independent_expenditures": null,
      "total_individual_contributions": null,
      "total_receipts": 551799.7,
      "treasurer_name": "EGERMAN, PAUL",
      "update_date": "2026-11-19"
    }
  ],
  "source_url": "https://api.open.fec.gov/v1/filings/?committee_id=C00500843&sort=-receipt_date&page=1&per_page=10",
  "total_count": 195,
  "total_pages": 20
}
```

### Response fields

| Field | Meaning |
|---|---|
| `records[].file_number` | Unique integer identifier assigned to the filing by the FEC. |
| `records[].form_type` | The FEC form designation code, such as F3, F3X, or F1. |
| `records[].receipt_date` | The date and time the report was received by the FEC, formatted as an ISO 8601 string. |
| `records[].coverage_start_date` | The starting date of the financial activity covered by the report, in YYYY-MM-DD format. |
| `records[].coverage_end_date` | The ending date of the financial activity covered by the report, in YYYY-MM-DD format. |
| `records[].total_receipts` | Total financial receipts reported by the committee for the reporting period in US dollars. |
| `records[].total_disbursements` | Total disbursements spent by the committee during the reporting period in US dollars. |
| `records[].cash_on_hand_end_period` | Cash balance remaining at the close of the reporting period in US dollars. |
| `records[].most_recent` | Boolean flag indicating whether this filing is the current active version rather than an amended predecessor. |
| `records[].pdf_url` | Direct URL to download the filed report as a PDF document. |

### Notes

- To view committee details or candidate profiles associated with filing IDs, refer to [fec/committees](/apis/fec/committees) and [fec/candidates](/apis/fec/candidates).
- Pagination is 1-based using `page` and `per_page` (maximum 100 rows per page), with subsequent requests taking the integer returned in `next_page`.
- Dates for `min_receipt_date` and `max_receipt_date` must use the YYYY-MM-DD format.
- Setting `most_recent` to true excludes superseded filings and only returns the final amended report version.
- Data comes from FEC and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fec/filings.json`](../../../catalog/models/fec/filings.json) · Store page: https://www.sandbase.ai/model/fec/filings
