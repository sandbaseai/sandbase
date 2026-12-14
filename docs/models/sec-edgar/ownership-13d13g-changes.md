# SEC EDGAR Ownership 13D13G Changes API: pricing, parameters and code examples

`sec-edgar/ownership-13d13g-changes` · data API · SEC EDGAR · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To catch up on every 13D/13G filed since a date without re-reading whole days.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sec-edgar/ownership-13d13g-changes", "since": "2026-12-08"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sec-edgar/ownership-13d13g-changes', {'since': '2026-12-08'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sec-edgar/ownership-13d13g-changes", {
  "since": "2026-12-08"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sec-edgar/ownership-13d13g-changes", sandbase.Params{
	"since": "2026-12-08",
})
```

Same call via the path form: `POST /v1/api/sec-edgar/ownership-13d13g-changes` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `forms` | array |  | Subset of the eight Schedule 13D/13G form types as the index spells them. Default: all eight. SCHEDULE 13D\|13G[/A] (since 2024-12-18) are structured XML; SC 13D\|13G[/A] are legacy free text, returned as index metadata…  |
| `since` | string | yes | First day (YYYY-MM-DD), inclusive. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `until` | string |  | Last day, inclusive. Default: since. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `page_size` | number |  | Filings per page (default 20); each structured filing costs one request.  |
| `continuation` | string |  | Opaque cursor from the previous page's meta.page.next_cursor. It pins the publication; when the source has moved on the call fails with invalid_input at /continuation (issue code publication_changed) instead of mixing…  |

## Details

This API retrieves newly added SEC Schedule 13D and 13G beneficial ownership filings sequentially across a date range. It takes a start date (`since`) and optional end date (`until`), with optional filters for specific form types and page size. Results advance day by day through the daily filing index without requiring callers to re-fetch entire days.

### Use cases

- Catch up on all newly published 5%+ beneficial ownership reports since a previous synchronization run.
- Monitor Schedule 13D and 13D/A filings daily to detect emerging shareholder activism and stake acquisitions.
- Stream new 13G passive institutional investor disclosures directly into downstream compliance pipelines.
- Backfill historical ownership filings day by day across a designated date range using cursor-based pagination.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sec-edgar/ownership-13d13g-changes" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"since": "2026-12-08"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `continuation` | string | No | Opaque cursor from the previous page's meta.page.next_cursor. It pins the publication; when the source has moved on the call fails with invalid_input at /continuation (issue code publication_changed) instead of mixing versions. |
| `forms` | array<string> | No | Subset of the eight Schedule 13D/13G form types as the index spells them. Default: all eight. SCHEDULE 13D/13G[/A] (since 2024-12-18) are structured XML; SC 13D/13G[/A] are legacy free text, returned as index metadata only. |
| `page_size` | number | No | Filings per page (default 20); each structured filing costs one request. |
| `since` | string | Yes | First day (YYYY-MM-DD), inclusive. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `until` | string | No | Last day, inclusive. Default: since. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 20,
  "date": "2026-12-08",
  "file_url": "https://www.sec.gov/Archives/edgar/daily-index/2026/QTR4/index.20261208.json",
  "has_more": true,
  "next_date": "2026-12-08",
  "observed_at_ms": 1797128963062,
  "offset": 0,
  "publication_id": "5afc0396a76bfa3548aa24d067b969bf",
  "published_at": "2026-12-09T03:07:13Z",
  "query": {
    "forms": [
      "SCHEDULE 13D"
    ],
    "page_size": 20
  },
  "records": [
    {
      "accession": "0000012208-26-000069",
      "amendment": true,
      "change_date": "2026-12-08",
      "change_type": "added",
      "complete_submission_url": "https://www.sec.gov/Archives/edgar/data/12208/0000012208-26-000069.txt",
      "cusips": [
        "090572207"
      ],
      "event_date": "2026-12-04",
      "event_date_as_filed": "12/04/2026",
      "filer_cik": "0000940805",
      "filing_date": "2026-12-08",
      "filing_folder_url": "https://www.sec.gov/Archives/edgar/data/12208/000001220826000069/",
      "form_type": "SCHEDULE 13D/A",
      "index_entities": [
        {
          "cik": "0000012208",
          "name": "BIO-RAD LABORATORIES, INC."
        }
      ],
      "issuer_cik": "0000012208",
      "issuer_name": "Bio-Rad Laboratories, Inc.",
      "primary_doc_url": "https://www.sec.gov/Archives/edgar/data/12208/000001220826000069/primary_doc.xml",
      "publication_id": "5afc0396a76bfa3548aa24d067b969bf",
      "reporting_person_count": 2,
      "reporting_persons": [
        {
          "aggregate_amount_owned": 3239498,
          "cik": "0000940805",
          "citizenship_or_organization": "X1",
          "comment": "EXPLANATORY NOTE:\nThis Amendment No. 8 to Schedule 13D (this \"Amendment No. 8\") amends and supplements the Schedule 13D filed with the Securities and Exchang...",
          "fund_type": "OO",
          "member_group": null,
          "name": "Norman D. Schwartz",
          "percent_of_class": 14.8,
          "shared_dispositive_power": 15685,
          "shared_voting_power": 15685,
          "sole_dispositive_power": 3223813,
          "sole_voting_power": 3223813,
          "type_of_reporting_person": "IN"
        }
      ],
      "retrieved_at": "2026-12-13T02:29:18Z",
      "rules": [],
      "schedule": "13D",
      "schema_version": "X0202",
      "security_class_title": "Class A Common Stock",
      "source_record_id": "0000012208-26-000069",
      "source_url": "https://www.sec.gov/Archives/edgar/data/12208/000001220826000069/primary_doc.xml",
      "structured": true,
      "structured_note": null,
      "submission_type": "SCHEDULE 13D/A"
    }
  ],
  "removals_note": "Additions only: the daily index never lists deletions or corrections; amendments arrive as SCHEDULE 13D/A and 13G/A filings, each a new accession.",
  "since": "2026-12-08",
  "source_url": "https://www.sec.gov/Archives/edgar/daily-index/2026/QTR4/index.20261208.json",
  "total_records": 43,
  "until": "2026-12-08"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of filing records returned in the current response page. |
| `has_more` | Indicates whether additional records remain to be fetched across the requested date window. |
| `records[].accession` | The unique SEC accession number assigned to the filing submission, formatted as a hyphenated string. |
| `records[].change_type` | The type of change recorded in the index, which is always "added" because the daily index is append-only. |
| `records[].form_type` | The specific filing form submitted, such as "SCHEDULE 13D", "SCHEDULE 13D/A", or legacy "SC 13D". |
| `records[].issuer_cik` | The 10-digit Central Index Key (CIK) identifying the company whose securities are being reported. |
| `records[].reporting_persons[].aggregate_amount_owned` | The total number of securities beneficially owned by the named reporting person. |
| `records[].reporting_persons[].percent_of_class` | The percentage of the total class of securities owned by the reporting person, expressed as a number from 0 to 100. |
| `records[].structured` | Boolean flag indicating whether the filing payload contains structured XML data rather than legacy plain text. |

### Notes

- Both `since` and `until` require `YYYY-MM-DD` date formatting; if `until` is omitted, it defaults to the `since` date.
- Pagination uses the opaque `continuation` cursor, which pins the index publication state; if publication updates mid-run, requests return an `invalid_input` error with code `publication_changed`.
- Amendments arrive as new accession entries with form types like `SCHEDULE 13D/A` rather than updates to prior records.
- For bulk queries covering a specific entity or issuer across time rather than an append feed, use [sec-edgar/ownership-13d13g-list](/apis/sec-edgar/ownership-13d13g-list).
- Data comes from SEC EDGAR and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sec-edgar/ownership-13d13g-changes.json`](../../../catalog/models/sec-edgar/ownership-13d13g-changes.json) · Store page: https://www.sandbase.ai/model/sec-edgar/ownership-13d13g-changes
