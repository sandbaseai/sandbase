# PubMed Summaries API: pricing, parameters and code examples

`pubmed/summaries` · data API · PubMed · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Batch lookup of bibliographic metadata for known ids (from `search`, `related`, a reference list or a DOI resolved with `resolve_ids`).

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "db": "pubmed",
  "missing": [],
  "observed_at_ms": 1790282883199,
  "records": [
    {
      "authors": [
        "Nejat N"
      ],
      "cited_by_count_pmc": null,
      "db": "pubmed",
      "doi": "10.64898/2026.09.14.751565",
      "epub_date": "2026 Sep 17",
      "id": "42779897",
      "issue": null,
      "journal": "bioRxiv",
      "journal_full": "bioRxiv : the preprint server for biology",
      "languages": [
        "eng"
      ],
      "last_author": "Rasgon JL",
      "pages": null,
      "pmcid": "PMC13596310",
      "pmid": "42779897",
      "pub_date": "2026 Sep 17",
      "publication_types": [
        "Journal Article"
      ],
      "record_status": "PubMed",
      "title": "Infectious transgenesis in arthropods.",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42779897/",
      "volume": null
    }
  ]
}
```

### Notes

- Data comes from PubMed and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pubmed/summaries.json`](../../../catalog/models/pubmed/summaries.json) · Store page: https://www.sandbase.ai/model/pubmed/summaries
