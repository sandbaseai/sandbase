# CourtListener Dockets Docket Entries API: pricing, parameters and code examples

`courtlistener/dockets-docket-entries` · data API · CourtListener · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

List the most recent docket entries of one federal PACER docket identified by its CourtListener docket_id (from search_dockets), oldest first by default.

## Pricing

- **$0.01 per call** (USD)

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

List the most recent docket entries of one federal PACER docket identified by its CourtListener docket_id (from search_dockets), oldest first by default. Keyless: each entry carries its entry number, filing date, full description, a free RECAP PDF link when CourtListener holds the document, or the PACER document id otherwise. Older entries need a CourtListener API token.

### When to use

List the most recent docket entries of one federal PACER docket identified by its CourtListener docket_id (from search_dockets), oldest first by default. Keyless: each entry carries its entry number, filing date, full description, a free RECAP PDF link when CourtListener holds the document, or the PACER document id otherwise. Older entries need a CourtListener API token.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 26,
  "count_approximate": true,
  "docket_id": 17068597,
  "entries": [
    {
      "attachment_number": null,
      "cited_opinion_ids": [],
      "description": "MOTION to Vacate, Set Aside or Correct Sentence (28 U.S.C. 2255). NO FURTHER ENTRIES. PLEASE SEE CRIMINAL CASE: 16-cr-541 (CM).Document filed by Grevy Gerard...",
      "docket_entry_id": null,
      "docket_id": 17068597,
      "document_id": null,
      "document_number": 1,
      "document_type": null,
      "entry_date_filed": "2020-04-13",
      "entry_number": 1,
      "is_available": false,
      "pacer_doc_id": "127026729913",
      "page_count": null,
      "pdf_url": null,
      "short_description": null,
      "snippet": null,
      "source_url": "https://www.courtlistener.com/docket/17068597/pierre-louis-v-united-states/?order_by=desc#entry-1"
    }
  ],
  "next_cursor": null,
  "observed_at_ms": 1793628589000,
  "previous_cursor": null,
  "returned": 26,
  "source_url": "https://www.courtlistener.com/docket/17068597/feed/"
}
```

### Notes

- Data comes from CourtListener through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/courtlistener/dockets-docket-entries.json`](../../../catalog/models/courtlistener/dockets-docket-entries.json) · Store page: https://www.sandbase.ai/model/courtlistener/dockets-docket-entries
