# PubMed Summaries API: pricing, parameters and code examples

`pubmed/summaries` · data API · PubMed · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Batch lookup of bibliographic metadata for known ids (from `search`, `related`, a reference list or a DOI resolved with `resolve_ids`).

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pubmed/summaries", "ids": ["[]"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pubmed/summaries', {'ids': ['[]']})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("pubmed/summaries", {
  "ids": [
    "[]"
  ]
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "pubmed/summaries", sandbase.Params{
	"ids": []any{"[]"},
})
```

Same call via the path form: `POST /v1/api/pubmed/summaries` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `db` | string |  | Entrez database: `pubmed` (citations and abstracts) or `pmc` (PubMed Central full-text articles).  |
| `ids` | array | yes | 1 to 50 identifiers.  |

## Details

This API retrieves bibliographic metadata summaries for up to 50 PubMed or PubMed Central records in a single request. It requires a list of numeric PMIDs or PMCIDs and accepts an optional database parameter specifying either pubmed or pmc. Returned data includes article titles, author names, publication dates, journal citations, DOIs, and citation counts.

### Use cases

- Hydrating citation details for lists of IDs obtained from pubmed/search.
- Formatting reference bibliographies using publication titles, authors, and page numbers.
- Checking citation counts and record availability across batches of PMC identifiers.
- Resolving journal issue, volume, and date metadata for academic document indexing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pubmed/summaries" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"ids": ["[]"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `db` | string | No | Entrez database: `pubmed` (citations and abstracts) or `pmc` (PubMed Central full-text articles). |
| `ids` | array<string> | Yes | 1 to 50 identifiers. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "c28988c76ae00411913b47eb9e8f56fa63b144cdaa7b32ce2a794810830019a9",
      "capability": "publications/summaries",
      "error": {
        "code": "invalid_option",
        "message": "pubmed-ncbi-nlm-nih-gov/summaries: data/ids/0 must match pattern \"^(PMC|pmc)?[0-9]{1,9}$\".",
        "status": 400
      },
      "feedbackRef": "aYXkU_JGhvy",
      "feedbackToken": "v1.WyJjMjg5ODhjNzZhZTAwNDExOTEzYjQ3ZWI5ZThmNTZmYTYzYjE0NGNkYWE3YjMyY2UyYTc5NDgxMDgzMDAxOWE5IiwicHVibWVkLW5jYmktbmxtLW5paC1nb3YiLCJwdWJsaWNhdGlvbnMvc3VtbWFyaW...",
      "provider": "pubmed-ncbi-nlm-nih-gov"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List containing the processing results or status reports for the operation. |
| `alexandria[].alexandriaId` | Unique 64-character hexadecimal identifier for the operation execution. |
| `alexandria[].capability` | Name of the service capability executed, such as publications/summaries. |
| `alexandria[].error.code` | Machine-readable string categorizing the error, such as invalid_option. |
| `alexandria[].error.message` | Text description of the error, including parameter validation failure details. |
| `alexandria[].error.status` | HTTP status code representing the error state. |
| `alexandria[].provider` | Identifier of the service provider handling the query. |

### Notes

- The ids array accepts 1 to 50 identifiers, where each identifier must match the regex pattern ^(PMC|pmc)?[0-9]{1,9}$.
- Identifiers not recognized by PubMed are listed under a missing array in successful responses, returning not_found if none resolve.
- Use [pubmed/article](/apis/pubmed/article) instead when full abstract texts or MeSH headings are required.
- Data comes from PubMed and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pubmed/summaries.json`](../../../catalog/models/pubmed/summaries.json) · Store page: https://www.sandbase.ai/model/pubmed/summaries
