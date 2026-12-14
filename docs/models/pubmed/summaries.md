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
  -d '{"model": "pubmed/summaries", "ids": ["32715554"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pubmed/summaries', {'ids': ['32715554']})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("pubmed/summaries", {
  "ids": [
    "32715554"
  ]
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "pubmed/summaries", sandbase.Params{
	"ids": []any{"32715554"},
})
```

Same call via the path form: `POST /v1/api/pubmed/summaries` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `db` | string |  | Entrez database: `pubmed` (citations and abstracts) or `pmc` (PubMed Central full-text articles).  |
| `ids` | array | yes | 1 to 50 identifiers.  |

## Details

The PubMed Summaries API returns bibliographic metadata for up to 50 PMIDs or PMCIDs in a single request. It provides core citation fields such as title, author list, journal, publication dates, identifier mappings, and record indexing status. It requires an array of record identifiers and accepts an optional database parameter.

### Use cases

- Populating citation details and journal metadata for article IDs returned by [pubmed/search](/apis/pubmed/search).
- Fetching standardized bibliographic references for a list of PMIDs extracted from a bibliography.
- Checking publication identifiers such as DOI and PMCID mappings for a known PubMed record.
- Retrieving indexing status and publication types in bulk across multiple biomedical papers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pubmed/summaries" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"ids": ["32715554"]}'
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
  "db": "pubmed",
  "missing": [],
  "observed_at_ms": 1797239593402,
  "records": [
    {
      "authors": [
        "Chaverra-Rodriguez D"
      ],
      "cited_by_count_pmc": null,
      "db": "pubmed",
      "doi": "10.1111/imb.12663",
      "epub_date": "2020 Aug 19",
      "id": "32715554",
      "issue": "6",
      "journal": "Insect Mol Biol",
      "journal_full": "Insect molecular biology",
      "languages": [
        "eng"
      ],
      "last_author": "Akbari OS",
      "pages": "569-577",
      "pmcid": null,
      "pmid": "32715554",
      "pub_date": "2020 Dec",
      "publication_types": [
        "Journal Article"
      ],
      "record_status": "PubMed - indexed for MEDLINE",
      "title": "Germline mutagenesis of Nasonia vitripennis through ovarian delivery of CRISPR-Cas9 ribonucleoprotein.",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32715554/",
      "volume": "29"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `db` | The Entrez database queried, such as pubmed or pmc. |
| `observed_at_ms` | Unix timestamp in milliseconds indicating when the response was generated. |
| `records[].id` | The primary record identifier matching the queried ID. |
| `records[].title` | The full title of the publication as a plain string. |
| `records[].authors[]` | Author names formatted as surname followed by initials. |
| `records[].journal` | The standard abbreviated name of the journal. |
| `records[].pub_date` | The print publication date string, typically formatted as year and month. |
| `records[].doi` | The Digital Object Identifier assigned to the article, or null if unavailable. |
| `records[].record_status` | The current indexing status in PubMed, such as 'PubMed - indexed for MEDLINE'. |

### Notes

- Accepts between 1 and 50 identifiers per request via the `ids` parameter.
- Identifiers that do not exist appear in the `missing` array rather than generating an error.
- Use [pubmed/article](/apis/pubmed/article) if you require abstract text or MeSH headings, which are not returned by this endpoint.
- Data comes from PubMed and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pubmed/summaries.json`](../../../catalog/models/pubmed/summaries.json) · Store page: https://www.sandbase.ai/model/pubmed/summaries
