# SEC EDGAR Daily Index Changes API: pricing, parameters and code examples

`sec-edgar/daily-index-changes` · data API · SEC EDGAR · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Incremental collection of new filings since a date; filter forms and 8-K items for M&A events.

## Pricing

- **$0.01 per call** (USD)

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

Additions to the EDGAR filings index between two dates, one published day per page (the daily files are the publisher's own change feed): the same records as daily_index_list with change_type=added and change_date, walking the quarter listings for the days that exist. Removals and corrections never appear in daily files; they surface only in the weekly full-index rebuild (see daily_index_status.full_index), which the downstream must diff.

### When to use

Incremental collection of new filings since a date; filter forms and 8-K items for M&A events.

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

### Notes

- Data comes from SEC EDGAR through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sec-edgar/daily-index-changes.json`](../../../catalog/models/sec-edgar/daily-index-changes.json) · Store page: https://www.sandbase.ai/model/sec-edgar/daily-index-changes
