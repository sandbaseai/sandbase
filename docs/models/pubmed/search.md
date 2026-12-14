# PubMed Search API: pricing, parameters and code examples

`pubmed/search` · data API · PubMed · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Start here to find PMIDs (or PMCIDs with `db=pmc`) for a topic, author or journal; then call `article` for the abstract and MeSH terms, `related` for similar/citing articles or `full_text` for open-access PMC text.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

Search PubMed or PMC with the full PubMed query syntax (`crispr[Title] AND 2024[dp]`, MeSH terms, field tags) through NCBI E-utilities esearch (ep-17), then fetch document summaries for the page through esummary (ep-18): title, authors, journal, dates, volume/issue/pages, publication types and PMID/PMCID/DOI. Offset-paginated (`offset`, `next_offset`); `total_count` is the full hit count and `query_translation` shows how PubMed expanded the query. Empty results are a valid empty page. `term` and `q` are aliases of `query`; `retmax` is an alias of `limit`. A `limit` above 50 is clamped to 50 and noted in `messages`. Unknown options are rejected by name.

### When to use

Start here to find PMIDs (or PMCIDs with `db=pmc`) for a topic, author or journal; then call `article` for the abstract and MeSH terms, `related` for similar/citing articles or `full_text` for open-access PMC text.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "db": "pubmed",
  "ids": [
    "42779897"
  ],
  "limit": 20,
  "messages": [],
  "next_offset": 20,
  "observed_at_ms": 1790282876532,
  "offset": 0,
  "query": "crispr gene editing",
  "query_translation": "(\"clustered regularly interspaced short palindromic repeats\"[MeSH Terms] OR (\"clustered\"[All Fields] AND \"regularly\"[All Fields] AND \"interspaced\"[All Fields...",
  "results": [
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
  ],
  "source_url": "https://pubmed.ncbi.nlm.nih.gov/?term=crispr+gene+editing",
  "total_count": 25455
}
```

### Notes

- Data comes from PubMed and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pubmed/search.json`](../../../catalog/models/pubmed/search.json) · Store page: https://www.sandbase.ai/model/pubmed/search
