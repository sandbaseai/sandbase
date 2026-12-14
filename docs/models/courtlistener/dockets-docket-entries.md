# CourtListener Dockets Docket Entries API: pricing, parameters and code examples

`courtlistener/dockets-docket-entries` · data API · CourtListener · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

List the most recent docket entries of one federal PACER docket identified by its CourtListener docket_id (from search_dockets), oldest first by default.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "courtlistener/dockets-docket-entries", "docket_id": 10}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('courtlistener/dockets-docket-entries', {'docket_id': 10})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("courtlistener/dockets-docket-entries", {
  "docket_id": 10
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "courtlistener/dockets-docket-entries", sandbase.Params{
	"docket_id": 10,
})
```

Same call via the path form: `POST /v1/api/courtlistener/dockets-docket-entries` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `query` | string |  | Words that must all appear in the entry description (case-insensitive).  |
| `cursor` | string |  | Not served keyless: the feeds have no further pages, so any cursor fails with a non-retryable upstream_blocked error.  |
| `order_by` | string |  | Order by.  |
| `docket_id` | number | yes | CourtListener docket id, e.g. 17068597 (the number in courtlistener.com/docket/17068597/...).  |
| `filed_after` | string |  | Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `filed_before` | string |  | Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `available_only` | boolean |  | Only entries whose PDF is in the RECAP archive.  |
| `document_number` | number |  | Document number.  |

## Details

This endpoint returns docket entries for a specific federal PACER court docket identified by its CourtListener docket ID. Each entry includes filing dates, document numbers, descriptions, and direct URLs to RECAP documents or CourtListener entry pages. It requires a valid `docket_id`, which can be retrieved using [courtlistener/dockets-search-dockets](/apis/courtlistener/dockets-search-dockets).

### Use cases

- Track newly filed motions, appearances, and orders on an active federal case.
- Filter docket entries within a case by date range or keyword to locate specific filings.
- Extract document entry numbers and PACER IDs to reference against primary court records.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/courtlistener/dockets-docket-entries" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"docket_id": 10}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `available_only` | boolean | No | Only entries whose PDF is in the RECAP archive. |
| `cursor` | string | No | Not served keyless: the feeds have no further pages, so any cursor fails with a non-retryable upstream_blocked error. |
| `docket_id` | number | Yes | CourtListener docket id, e.g. 17068597 (the number in courtlistener.com/docket/17068597/...). |
| `document_number` | number | No | Document number. |
| `filed_after` | string | No | Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `filed_before` | string | No | Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `order_by` | string | No | Order by. |
| `query` | string | No | Words that must all appear in the entry description (case-insensitive). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 10,
  "count_approximate": true,
  "docket_id": 10,
  "entries": [
    {
      "attachment_number": null,
      "cited_opinion_ids": [],
      "description": "[10586172] Entry of appearance filed by Mr. Thomas M. Hnasko for Jolessa Wade, Leah Turner, Ruby Tsao, Araceli Gutierrez, Danya Granado, Markietta Ford, Bret...",
      "docket_entry_id": null,
      "docket_id": 10,
      "document_id": null,
      "document_number": 10010046439,
      "document_type": null,
      "entry_date_filed": "2018-08-31",
      "entry_number": 10010046439,
      "is_available": false,
      "pacer_doc_id": null,
      "page_count": null,
      "pdf_url": null,
      "short_description": null,
      "snippet": null,
      "source_url": "https://www.courtlistener.com/docket/10/turner-v-chipotle-mexican-grill/?order_by=desc#entry-10010046439"
    }
  ],
  "next_cursor": null,
  "observed_at_ms": 1797167786157,
  "previous_cursor": null,
  "returned": 10,
  "source_url": "https://www.courtlistener.com/docket/10/feed/"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total or approximate number of entries matching the request criteria. |
| `docket_id` | The unique numerical identifier of the CourtListener docket. |
| `entries[].entry_number` | The filing sequence or document number assigned to the docket entry, or null if unassigned. |
| `entries[].entry_date_filed` | The date the entry was filed on the docket, formatted as YYYY-MM-DD. |
| `entries[].description` | The full text description and summary of the docket entry filing. |
| `entries[].is_available` | Boolean indicating whether a document file or RECAP PDF is available for this entry. |
| `entries[].pdf_url` | The direct URL to download the document PDF from the RECAP archive, or null if unavailable. |
| `entries[].source_url` | The web URL to the specific entry or minute on CourtListener. |
| `observed_at_ms` | The Unix epoch timestamp in milliseconds when the docket feed was fetched. |

### Notes

- Date parameters `filed_after` and `filed_before` must strictly follow the `YYYY-MM-DD` format.
- Pagination via the `cursor` parameter is not supported for keyless requests; providing a cursor will result in an upstream error.
- You can discover case identifiers using [courtlistener/dockets-search-dockets](/apis/courtlistener/dockets-search-dockets) before querying docket entries.
- Set `available_only` to `true` to restrict returned entries solely to those with accessible RECAP PDFs.
- Data comes from CourtListener and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/courtlistener/dockets-docket-entries.json`](../../../catalog/models/courtlistener/dockets-docket-entries.json) · Store page: https://www.sandbase.ai/model/courtlistener/dockets-docket-entries
