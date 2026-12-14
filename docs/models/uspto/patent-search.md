# USPTO Patent Search API: pricing, parameters and code examples

`uspto/patent-search` · data API · USPTO · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Start here to find patents or publications by title, number, assignee, inventor or classification; pass `patents[].guid` to `patent_document`.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "uspto/patent-search", "query": "\"quantum computing\".ti."}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('uspto/patent-search', {'query': '"quantum computing".ti.'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("uspto/patent-search", {
  "query": "\"quantum computing\".ti."
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "uspto/patent-search", sandbase.Params{
	"query": "\"quantum computing\".ti.",
})
```

Same call via the path form: `POST /v1/api/uspto/patent-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `query` | string | yes | Patent Public Search BRS query, e.g. `"quantum computing".ti.` (title), `11234567.pn.` (document number), `(SharkNinja).as.` (assignee), `G06N10/00.cpc.`.  |
| `start` | number |  | Zero-based offset of the first result; pass the previous page's `next_start` to continue. ppubs caps an anonymous query at 1000 documents.  |
| `databases` | array |  | Collections to search: US-PGPUB (pre-grant publications), USPAT (granted patents), USOCR (OCR of pre-1976 patents). Default: all three.  |
| `page_size` | number |  | Page size.  |

## Details

The USPTO Patent Search API searches US granted patents and pre-grant publications using Patent Public Search BRS syntax and returns matching records sorted by publication date descending. It requires a query string supporting field qualifiers such as title, document number, assignee, or classification codes, with optional parameters for pagination and database selection.

### Use cases

- Locate patent publications and granted patents filed under specific technology classifications like CPC or IPC.
- Monitor newly published patent applications and granted assets assigned to a competitor organization.
- Retrieve unique document GUID identifiers required to fetch full text and claims via the patent document endpoint.
- Perform keyword-based prior art searches across titles and publication abstracts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/uspto/patent-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "\"quantum computing\".ti."}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `databases` | array<string> | No | Collections to search: US-PGPUB (pre-grant publications), USPAT (granted patents), USOCR (OCR of pre-1976 patents). Default: all three. |
| `page_size` | number | No | Page size. |
| `query` | string | Yes | Patent Public Search BRS query, e.g. `"quantum computing".ti.` (title), `11234567.pn.` (document number), `(SharkNinja).as.` (assignee), `G06N10/00.cpc.`. |
| `start` | number | No | Zero-based offset of the first result; pass the previous page's `next_start` to continue. ppubs caps an anonymous query at 1000 documents. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 25,
  "databases": [
    "US-PGPUB"
  ],
  "next_start": 25,
  "observed_at_ms": 1797184398714,
  "patents": [
    {
      "applicant_names": [
        "LG ELECTRONICS INC."
      ],
      "application_filing_date": "2026-05-18T00:00:00Z",
      "application_number": "19/680659",
      "assignee_names": [
        "LG ELECTRONICS INC."
      ],
      "cpc_inventive": [
        "G06N10/20"
      ],
      "database": "US-PGPUB",
      "date_published": "2026-12-10T00:00:00Z",
      "document_id": "US 20260397898 A1",
      "family_id": 102323385,
      "guid": "US-20260397898-A1",
      "invention_title": "QUANTUM COMPUTING DEVICE FOR QUANTUM SYSTEM SIMULATION AND DESIGN VALIDATION AND METHOD THEREOF",
      "inventors_short": "BAKER; Jack et al.",
      "ipc_codes": [
        "G06N10/20"
      ],
      "kind_code": "A1",
      "page_count": 27,
      "primary_examiner": null,
      "publication_number": "20260397898",
      "source_url": "https://ppubs.uspto.gov/pubwebapp/external.html?q=20260397898.pn.&db=US-PGPUB"
    }
  ],
  "query": "\"quantum computing\".ti.",
  "source_url": "https://ppubs.uspto.gov/pubwebapp/external.html?q=%22quantum%20computing%22.ti.&db=US-PGPUB%2CUSPAT%2CUSOCR",
  "start": 0,
  "total_results": 702
}
```

### Response fields

| Field | Meaning |
|---|---|
| `total_results` | The total count of patent documents matching the search query across the selected databases. |
| `next_start` | The zero-based offset value to pass into the start parameter to fetch the next page of results. |
| `patents[].guid` | The unique document identifier formatted with hyphens, used as the key for full-text lookup in related endpoints. |
| `patents[].document_id` | The official document identifier string comprising country code, publication number, and kind code. |
| `patents[].date_published` | The publication date of the patent or pre-grant application in ISO 8601 UTC format. |
| `patents[].application_filing_date` | The date the patent application was originally filed in ISO 8601 UTC format. |
| `patents[].assignee_names[]` | The legal entities or individuals assigned ownership of the patent document. |
| `patents[].cpc_inventive[]` | The inventive Cooperative Patent Classification (CPC) codes assigned to the invention. |
| `patents[].database` | The specific USPTO collection containing the record, such as US-PGPUB, USPAT, or USOCR. |

### Notes

- Queries require USPTO BRS field syntax, such as `"quantum computing".ti.` for titles, `11234567.pn.` for document numbers, or `(SharkNinja).as.` for assignees.
- Pagination uses zero-based indexing via `start` and `page_size`, but USPTO limits anonymous queries to a maximum of 1,000 documents.
- Pass the value from `patents[].guid` into [uspto/patent-document](/apis/uspto/patent-document) to retrieve full patent descriptions and claims.
- Data comes from USPTO and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/uspto/patent-search.json`](../../../catalog/models/uspto/patent-search.json) · Store page: https://www.sandbase.ai/model/uspto/patent-search
