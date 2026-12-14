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

This API executes standard search queries against PubMed or PubMed Central and returns matching publication IDs alongside metadata summaries. It requires a query string, supporting standard PubMed field tags, MeSH terms, and date ranges. By default, it returns article titles, authors, journals, publication dates, and persistent identifiers.

### Use cases

- Find PubMed IDs (PMIDs) or PMCIDs for literature matching a specific set of keywords or MeSH terms.
- Retrieve publication metadata for recent studies published within a specific date window.
- Gather a list of candidate articles written by a specific author or published in a target journal.
- Obtain an initial set of article IDs before calling [pubmed/article](/apis/pubmed/article) for full abstracts or [pubmed/full-text](/apis/pubmed/full-text) for open-access content.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pubmed/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": ["crispr gene editing"]}'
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
  "db": "pubmed",
  "ids": [
    "43180964"
  ],
  "limit": 20,
  "messages": [],
  "next_offset": 20,
  "observed_at_ms": 1797239591714,
  "offset": 0,
  "query": "crispr gene editing",
  "query_translation": "(\"clustered regularly interspaced short palindromic repeats\"[MeSH Terms] OR (\"clustered\"[All Fields] AND \"regularly\"[All Fields] AND \"interspaced\"[All Fields...",
  "results": [
    {
      "authors": [
        "Choudhary N"
      ],
      "cited_by_count_pmc": null,
      "db": "pubmed",
      "doi": "10.1080/1750743X.2026.2774620",
      "epub_date": "2026 Dec 13",
      "id": "43180964",
      "issue": null,
      "journal": "Immunotherapy",
      "journal_full": "Immunotherapy",
      "languages": [
        "eng"
      ],
      "last_author": "Kumar M",
      "pages": "1-22",
      "pmcid": null,
      "pmid": "43180964",
      "pub_date": "2026 Dec 13",
      "publication_types": [
        "Journal Article"
      ],
      "record_status": "PubMed - as supplied by publisher",
      "title": "CCR5-edited hematopoietic stem cells for functional HIV cure: advances, challenges, and future perspectives.",
      "url": "https://pubmed.ncbi.nlm.nih.gov/43180964/",
      "volume": null
    }
  ],
  "source_url": "https://pubmed.ncbi.nlm.nih.gov/?term=crispr+gene+editing",
  "total_count": 26085
}
```

### Response fields

| Field | Meaning |
|---|---|
| `total_count` | Total number of articles matching the search criteria across the selected database. |
| `query_translation` | The expanded query string after PubMed applies automatic term mapping and MeSH term expansions. |
| `ids[]` | List of database record IDs (PMIDs or PMCIDs) matching the query on the current page. |
| `results[].id` | The unique identifier of the publication, matching its PMID or PMCID as a string. |
| `results[].title` | The full title of the publication. |
| `results[].authors[]` | List of author names formatted as last name and initials. |
| `results[].doi` | Digital Object Identifier for the article, or null if unassigned. |
| `results[].pub_date` | Print or formal publication date formatted as year and month or day string. |
| `results[].cited_by_count_pmc` | Number of times the article is cited in PubMed Central, or null if unavailable. |
| `next_offset` | Zero-based index of the next page of results, used for pagination. |

### Notes

- Pagination is offset-based via `offset` and `limit`, with `limit` capped at 50 results per request and `offset` + `limit` capped at 10,000.
- Setting `include_summaries` to false omits the `results` array and returns only matching IDs in `ids`.
- Both `min_date` and `max_date` must be provided together when filtering by publication date (`YYYY`, `YYYY/MM`, or `YYYY/MM/DD`).
- Pass returned PMIDs to [pubmed/article](/apis/pubmed/article) to retrieve abstracts or [pubmed/related](/apis/pubmed/related) to find citing and similar publications.
- Data comes from PubMed and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pubmed/search.json`](../../../catalog/models/pubmed/search.json) · Store page: https://www.sandbase.ai/model/pubmed/search
