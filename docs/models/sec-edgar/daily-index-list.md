# SEC EDGAR Daily Index List API: pricing, parameters and code examples

`sec-edgar/daily-index-list` · data API · SEC EDGAR · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Collect every filing of a business day, or the day's 8-Ks with given items.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sec-edgar/daily-index-list", "date": "2026-12-10"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sec-edgar/daily-index-list', {'date': '2026-12-10'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sec-edgar/daily-index-list", {
  "date": "2026-12-10"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sec-edgar/daily-index-list", sandbase.Params{
	"date": "2026-12-10",
})
```

Same call via the path form: `POST /v1/api/sec-edgar/daily-index-list` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `date` | string | yes | Business day (YYYY-MM-DD). Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `join` | string |  | Which rows are joined with the filer's submissions JSON for items and the primary document: 8-K (default: 8-K and 8-K/A), all, or none.  |
| `forms` | array |  | Exact form types as the index spells them (8-K, 8-K/A, 10-Q, SCHEDULE 13D). Default: every form.  |
| `items` | array |  | 8-K item codes (2.01, 1.01, 1.02, 5.01 ...). Filters after the submissions join, so a page can carry fewer records than page_size; M&A: 2.01 completion, 1.01 agreement (noisy), 1.02 termination, 5.01 change in control.  |
| `page_size` | number |  | Filings per page (default 50). Each joined filer costs one submissions request.  |
| `continuation` | string |  | Opaque cursor from the previous page's meta.page.next_cursor. It pins the publication; when the source has moved on the call fails with invalid_input at /continuation (issue code publication_changed) instead of mixing…  |

## Details

This API retrieves a full day's SEC EDGAR filings compiled from daily index files, with co-filer entries merged into a single record per accession number. It requires a calendar date formatted as YYYY-MM-DD and supports filtering by form types, 8-K item codes, and join strategies for filing metadata.

### Use cases

- Download every public filing submitted to EDGAR on a designated business day.
- Monitor daily 8-K filings filtered by specific event codes such as material agreements or control changes.
- Collect complete daily submission URLs and accession numbers to populate downstream SEC archive storage.
- Track daily proxy statements, annual reports, or tender offers by specifying target form types.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sec-edgar/daily-index-list" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"date": "2026-12-10"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `continuation` | string | No | Opaque cursor from the previous page's meta.page.next_cursor. It pins the publication; when the source has moved on the call fails with invalid_input at /continuation (issue code publication_changed) instead of mixing versions. |
| `date` | string | Yes | Business day (YYYY-MM-DD). Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `forms` | array<string> | No | Exact form types as the index spells them (8-K, 8-K/A, 10-Q, SCHEDULE 13D). Default: every form. |
| `items` | array<string> | No | 8-K item codes (2.01, 1.01, 1.02, 5.01 ...). Filters after the submissions join, so a page can carry fewer records than page_size; M&A: 2.01 completion, 1.01 agreement (noisy), 1.02 termination, 5.01 change in control. |
| `join` | string | No | Which rows are joined with the filer's submissions JSON for items and the primary document: 8-K (default: 8-K and 8-K/A), all, or none. |
| `page_size` | number | No | Filings per page (default 50). Each joined filer costs one submissions request. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 50,
  "date": "2026-12-10",
  "file_url": "https://www.sec.gov/Archives/edgar/daily-index/2026/QTR4/index.20261210.json",
  "has_more": true,
  "next_offset": 50,
  "observed_at_ms": 1797128950502,
  "offset": 0,
  "page_filings": 50,
  "publication_id": "5445066e9f238b64d4630b6ce41cb6a5",
  "published_at": "2026-12-11T03:08:34Z",
  "query": {
    "forms": [],
    "items": [],
    "join": "8-K",
    "page_size": 50
  },
  "records": [
    {
      "acceptance_datetime": null,
      "accession": "0001620564-26-000012",
      "act": null,
      "cik": "0000001800",
      "co_filer_ciks": [
        "0001620564"
      ],
      "company_name": "ABBOTT LABORATORIES",
      "complete_submission_url": "https://www.sec.gov/Archives/edgar/data/1800/0001620564-26-000012.txt",
      "file_number": null,
      "filed": "2026-12-10",
      "filing_index_url": "https://www.sec.gov/Archives/edgar/data/1800/000162056426000012/0001620564-26-000012-index.htm",
      "form": "4",
      "index_file_name": "edgar/data/1800/0001620564-26-000012.txt",
      "is_inline_xbrl": null,
      "is_xbrl": null,
      "items": null,
      "items_source": null,
      "primary_document": null,
      "primary_document_description": null,
      "primary_document_url": null,
      "publication_id": "5445066e9f238b64d4630b6ce41cb6a5",
      "report_date": null,
      "retrieved_at": "2026-12-13T02:29:10Z",
      "size_bytes": null,
      "source_record_id": "0001620564-26-000012",
      "source_url": "https://www.sec.gov/Archives/edgar/data/1800/000162056426000012/0001620564-26-000012-index.htm"
    }
  ],
  "source_url": "https://www.sec.gov/Archives/edgar/daily-index/2026/QTR4/index.20261210.json",
  "submissions_fetched": 3,
  "total_records": 2269,
  "total_rows": 3413
}
```

### Response fields

| Field | Meaning |
|---|---|
| `date` | The business date represented by the index in YYYY-MM-DD format. |
| `publication_id` | The unique identifier or ETag hash pinning the specific publication version of the index file. |
| `total_records` | The total number of unique accession filing records available for the day after merging co-filers. |
| `records[].accession` | The unique 20-character EDGAR accession number identifying the filing. |
| `records[].cik` | The ten-digit Central Index Key of the primary entity filing the document. |
| `records[].co_filer_ciks` | An array of CIK strings for any co-filers associated with the accession. |
| `records[].form` | The exact SEC form designation, such as 4, 8-K, or DEF 14A. |
| `records[].complete_submission_url` | The direct SEC archive URL pointing to the raw text submission file. |
| `records[].items` | An array of 8-K item codes associated with the filing, populated when metadata joining is enabled. |

### Notes

- Date values must match the pattern YYYY-MM-DD; pagination uses an opaque cursor that pins the underlying index version to prevent inconsistencies.
- Filtering by 8-K item codes applies after the filer submissions join, which can cause returned page sizes to be smaller than the requested limit.
- The join parameter determines which records are enriched with submission details such as items and acceptance times, defaulting to 8-K filings.
- To track revisions and new filings across days, refer to [sec-edgar/daily-index-changes](/apis/sec-edgar/daily-index-changes) or check daily file availability with [sec-edgar/daily-index-status](/apis/sec-edgar/daily-index-status).
- Data comes from SEC EDGAR and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sec-edgar/daily-index-list.json`](../../../catalog/models/sec-edgar/daily-index-list.json) · Store page: https://www.sandbase.ai/model/sec-edgar/daily-index-list
