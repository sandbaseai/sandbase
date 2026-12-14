# SEC EDGAR Daily Index Changes API: pricing, parameters and code examples

`sec-edgar/daily-index-changes` · data API · SEC EDGAR · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Incremental collection of new filings since a date; filter forms and 8-K items for M&A events.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sec-edgar/daily-index-changes", "since": "2026-12-08"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sec-edgar/daily-index-changes', {'since': '2026-12-08'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sec-edgar/daily-index-changes", {
  "since": "2026-12-08"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sec-edgar/daily-index-changes", sandbase.Params{
	"since": "2026-12-08",
})
```

Same call via the path form: `POST /v1/api/sec-edgar/daily-index-changes` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `join` | string |  | Which rows are joined with the filer's submissions JSON for items and the primary document: 8-K (default: 8-K and 8-K/A), all, or none.  |
| `forms` | array |  | Exact form types as the index spells them (8-K, 8-K/A, 10-Q, SCHEDULE 13D). Default: every form.  |
| `items` | array |  | 8-K item codes (2.01, 1.01, 1.02, 5.01 ...). Filters after the submissions join, so a page can carry fewer records than page_size; M&A: 2.01 completion, 1.01 agreement (noisy), 1.02 termination, 5.01 change in control.  |
| `since` | string | yes | First day (YYYY-MM-DD), inclusive. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `until` | string |  | Last day, inclusive. Default: since. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `page_size` | number |  | Filings per page (default 50). Each joined filer costs one submissions request.  |
| `continuation` | string |  | Opaque cursor from the previous page's meta.page.next_cursor. It pins the publication; when the source has moved on the call fails with invalid_input at /continuation (issue code publication_changed) instead of mixing…  |

## Details

This API retrieves daily additions to the SEC EDGAR filings index across a specified date range, returning one published day per page. Requests require at least a starting date (`since`) and accept optional parameters to filter by form types and 8-K item codes. Removals and corrections are not tracked in this daily feed and must be identified by diffing the weekly full index.

### Use cases

- Stream newly published EDGAR filings incrementally day by day starting from a specific date.
- Track corporate mergers and acquisitions by filtering for Form 8-K filings with items 1.01 or 2.01.
- Monitor executive changes and board appointments using 8-K item code 5.02.
- Retrieve direct URLs to newly submitted primary documents and complete submission text files.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sec-edgar/daily-index-changes" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"since": "2026-12-08"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `continuation` | string | No | Opaque cursor from the previous page's meta.page.next_cursor. It pins the publication; when the source has moved on the call fails with invalid_input at /continuation (issue code publication_changed) instead of mixing versions. |
| `forms` | array<string> | No | Exact form types as the index spells them (8-K, 8-K/A, 10-Q, SCHEDULE 13D). Default: every form. |
| `items` | array<string> | No | 8-K item codes (2.01, 1.01, 1.02, 5.01 ...). Filters after the submissions join, so a page can carry fewer records than page_size; M&A: 2.01 completion, 1.01 agreement (noisy), 1.02 termination, 5.01 change in control. |
| `join` | string | No | Which rows are joined with the filer's submissions JSON for items and the primary document: 8-K (default: 8-K and 8-K/A), all, or none. |
| `page_size` | number | No | Filings per page (default 50). Each joined filer costs one submissions request. |
| `since` | string | Yes | First day (YYYY-MM-DD), inclusive. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `until` | string | No | Last day, inclusive. Default: since. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 50,
  "date": "2026-12-08",
  "file_url": "https://www.sec.gov/Archives/edgar/daily-index/2026/QTR4/index.20261208.json",
  "has_more": true,
  "next_date": "2026-12-08",
  "observed_at_ms": 1797128949769,
  "offset": 0,
  "page_filings": 50,
  "publication_id": "5afc0396a76bfa3548aa24d067b969bf",
  "published_at": "2026-12-09T03:07:13Z",
  "query": {
    "forms": [],
    "items": [],
    "join": "8-K",
    "page_size": 50
  },
  "records": [
    {
      "acceptance_datetime": null,
      "accession": "0001620564-26-000010",
      "act": null,
      "change_date": "2026-12-08",
      "change_type": "added",
      "cik": "0000001800",
      "co_filer_ciks": [
        "0001620564"
      ],
      "company_name": "ABBOTT LABORATORIES",
      "complete_submission_url": "https://www.sec.gov/Archives/edgar/data/1800/0001620564-26-000010.txt",
      "file_number": null,
      "filed": "2026-12-08",
      "filing_index_url": "https://www.sec.gov/Archives/edgar/data/1800/000162056426000010/0001620564-26-000010-index.htm",
      "form": "144",
      "index_file_name": "edgar/data/1800/0001620564-26-000010.txt",
      "is_inline_xbrl": null,
      "is_xbrl": null,
      "items": null,
      "items_source": null,
      "primary_document": null,
      "primary_document_description": null,
      "primary_document_url": null,
      "publication_id": "5afc0396a76bfa3548aa24d067b969bf",
      "report_date": null,
      "retrieved_at": "2026-12-13T02:29:09Z",
      "size_bytes": null,
      "source_record_id": "0001620564-26-000010",
      "source_url": "https://www.sec.gov/Archives/edgar/data/1800/000162056426000010/0001620564-26-000010-index.htm"
    }
  ],
  "removals_note": "Additions only: the daily index never lists deletions or corrections; those appear in the weekly full-index rebuild, which the downstream must diff.",
  "since": "2026-12-08",
  "source_url": "https://www.sec.gov/Archives/edgar/daily-index/2026/QTR4/index.20261208.json",
  "submissions_fetched": 3,
  "total_records": 2515,
  "until": "2026-12-08"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `records[].accession` | The unique SEC accession number assigned to the filing, formatted as a 20-character string with hyphens. |
| `records[].cik` | The Central Index Key identifying the primary filing entity, padded to 10 digits. |
| `records[].form` | The specific form type submitted, such as 8-K, 144, or 10-Q. |
| `records[].items[].code` | The numeric item code reported on a Form 8-K, such as 5.02 or 7.01. |
| `records[].items[].title` | The descriptive title of the disclosure topic corresponding to the 8-K item code. |
| `records[].primary_document_url` | The direct HTTPS link to the filing's primary disclosure document on the SEC website. |
| `records[].size_bytes` | The file size of the submission in bytes. |
| `records[].acceptance_datetime` | The ISO 8601 timestamp indicating when EDGAR accepted the filing. |
| `total_records` | The total count of added filing records matching the query across the date window. |
| `has_more` | A boolean indicating whether additional pages of index records remain to be fetched. |

### Notes

- Date parameters `since` and `until` must follow the `YYYY-MM-DD` format; `until` defaults to the value of `since` if omitted.
- Pagination uses an opaque cursor string via `continuation` which pins the publication; calls fail with an `invalid_input` error at `/continuation` if the source publication updates between requests.
- Filtering by 8-K `items` is applied after joining submissions, which can cause the returned `records` count on a page to be lower than `page_size`.
- To discover deleted or modified filings not tracked in this daily additions feed, compare changes against the weekly index using [sec-edgar/daily-index-status](/apis/sec-edgar/daily-index-status).
- Data comes from SEC EDGAR and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sec-edgar/daily-index-changes.json`](../../../catalog/models/sec-edgar/daily-index-changes.json) · Store page: https://www.sandbase.ai/model/sec-edgar/daily-index-changes
