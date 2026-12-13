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

Document summaries for up to 50 PMIDs (or PMCIDs with `db=pmc`) in one NCBI E-utilities esummary call (ep-18): title, authors, journal, publication and e-publication dates, volume/issue/pages, publication types, languages, PMID/PMCID/DOI, PMC cited-by count and record status. Ids PubMed does not know are listed in `missing`; when none resolve the result is `not_found`.

### When to use

Batch lookup of bibliographic metadata for known ids (from `search`, `related`, a reference list or a DOI resolved with `resolve_ids`). Use `article` when you need the abstract or MeSH headings.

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

### Notes

- Data comes from PubMed through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pubmed/summaries.json`](../../../catalog/models/pubmed/summaries.json) · Store page: https://www.sandbase.ai/model/pubmed/summaries
