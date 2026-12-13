# PubMed Search API: pricing, parameters and code examples

`pubmed/search` · data API · PubMed · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Start here to find PMIDs (or PMCIDs with `db=pmc`) for a topic, author or journal; then call `article` for the abstract and MeSH terms, `related` for similar/citing articles or `full_text` for open-access PMC text.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pubmed/search"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pubmed/search', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("pubmed/search", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "pubmed/search", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/pubmed/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | array |  | Alias of `query`.  |
| `db` | string |  | Entrez database: `pubmed` (citations and abstracts) or `pmc` (PubMed Central full-text articles).  |
| `sort` | string |  | `relevance` (PubMed best match) or `pub_date` (newest first).  |
| `term` | array |  | Alias of `query`.  |
| `limit` | string |  | Results per page (esearch retmax). Values above 50 are clamped to 50 and noted in `messages`. `retmax` is an alias. A numeric string is accepted.  |
| `query` | array |  | PubMed query; free text or field-tagged syntax exactly as accepted by the PubMed search box. Also accepted as `term` or `q`. A list of terms is joined with spaces.  |
| `offset` | string |  | Zero-based index of the first result (esearch retstart). E-utilities cap offset + limit at 10,000. A numeric string is accepted.  |
| `retmax` | string |  | Alias of `limit`. Values above 50 are clamped to 50 and noted in `messages`.  |
| `max_date` | string |  | Latest publication date, same forms as `min_date`. Requires `min_date`. A year number is accepted.  |
| `min_date` | string |  | Earliest publication date, `YYYY`, `YYYY/MM` or `YYYY/MM/DD` (esearch mindate with datetype=pdat). Requires `max_date`. A year number is accepted.  |
| `include_summaries` | boolean |  | When false, skip the esummary call and return ids only (one upstream request instead of two).  |

## Details

Searches PubMed or PubMed Central (PMC) using standard PubMed query syntax and returns matching publication IDs alongside document summaries like titles, authors, and journal metadata. Requests require a search expression passed via `query`, `term`, or `q`. Optional filters allow narrowing results by database, sort order, and publication date ranges.

### Use cases

- Find recent PubMed identifiers (PMIDs) for a specific biomedical topic using field tags and MeSH terms.
- Retrieve open-access PMCIDs matching study keywords across PubMed Central.
- Filter an author's publication list between specific years to collect citation summaries.
- Fetch matching article IDs efficiently without summary metadata by disabling summary inclusion.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pubmed/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `db` | string | No | Entrez database: `pubmed` (citations and abstracts) or `pmc` (PubMed Central full-text articles). |
| `include_summaries` | boolean | No | When false, skip the esummary call and return ids only (one upstream request instead of two). |
| `limit` | string | No | Results per page (esearch retmax). Values above 50 are clamped to 50 and noted in `messages`. `retmax` is an alias. A numeric string is accepted. |
| `max_date` | string | No | Latest publication date, same forms as `min_date`. Requires `min_date`. A year number is accepted. |
| `min_date` | string | No | Earliest publication date, `YYYY`, `YYYY/MM` or `YYYY/MM/DD` (esearch mindate with datetype=pdat). Requires `max_date`. A year number is accepted. |
| `offset` | string | No | Zero-based index of the first result (esearch retstart). E-utilities cap offset + limit at 10,000. A numeric string is accepted. |
| `q` | array<string> | No | Alias of `query`. |
| `query` | array<string> | No | PubMed query; free text or field-tagged syntax exactly as accepted by the PubMed search box. Also accepted as `term` or `q`. A list of terms is joined with spaces. |
| `retmax` | string | No | Alias of `limit`. Values above 50 are clamped to 50 and noted in `messages`. |
| `sort` | string | No | `relevance` (PubMed best match) or `pub_date` (newest first). |
| `term` | array<string> | No | Alias of `query`. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "99078e45af6ba5a18be64e5047520f114763293451d994a4921d6c2b534b3f1d",
      "capability": "publications/search",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: query: `search` requires `query` (also accepted as `term` or `q`)",
        "status": 400
      },
      "feedbackRef": "aQdoi9UuWxl",
      "feedbackToken": "v1.WyI5OTA3OGU0NWFmNmJhNWExOGJlNjRlNTA0NzUyMGYxMTQ3NjMyOTM0NTFkOTk0YTQ5MjFkNmMyYjUzNGIzZjFkIiwicHVibWVkLW5jYmktbmxtLW5paC1nb3YiLCJwdWJsaWNhdGlvbnMvc2VhcmNoIi...",
      "provider": "pubmed-ncbi-nlm-nih-gov",
      "providerRequestId": "26119ee6-4c8f-4c0d-8421-9a4d4b7997d8",
      "workflowRunId": "26119ee6-4c8f-4c0d-8421-9a4d4b7997d8"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique hex-encoded tracking identifier for the execution record. |
| `alexandria[].capability` | The specific service capability executed, such as publications/search. |
| `alexandria[].error.code` | Error classification code, such as invalid_option when mandatory inputs are missing. |
| `alexandria[].error.message` | Human-readable explanation of why the search request failed validation. |
| `alexandria[].error.status` | HTTP status code representing the error state, such as 400 for client errors. |
| `alexandria[].provider` | Identifier of the upstream data source supplying the records. |
| `alexandria[].workflowRunId` | UUID assigned to trace the end-to-end execution run. |

### Notes

- Requests require `query`, `term`, or `q`; unsupplied or unknown options will result in an `invalid_option` error.
- Results support offset pagination via `offset` and `limit`, with `limit` capped at 50 per page and total depth (`offset` + `limit`) restricted to 10,000.
- Setting `include_summaries` to false skips metadata extraction and returns only identifier records.
- Once IDs are retrieved, use [pubmed/article](/apis/pubmed/article) to fetch abstracts and MeSH headings, or [pubmed/full-text](/apis/pubmed/full-text) for open-access content.
- Data comes from PubMed and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pubmed/search.json`](../../../catalog/models/pubmed/search.json) · Store page: https://www.sandbase.ai/model/pubmed/search
