# Europe PMC Search API: pricing, parameters and code examples

`europepmc/search` · data API · Europe PMC · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Start here to find papers or preprints on a topic, method, gene, dataset or grant, then call `get` for the abstract and full record, `annotations` for the genes, diseases, chemicals and accessions text-mined from an…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "europepmc/search", "query": "furin cleavage site"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('europepmc/search', {'query': 'furin cleavage site'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("europepmc/search", {
  "query": "furin cleavage site"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "europepmc/search", sandbase.Params{
	"query": "furin cleavage site",
})
```

Same call via the path form: `POST /v1/api/europepmc/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | `relevance` (Europe PMC's ranking), `newest` (first publication date) or `most_cited`.  |
| `limit` | number |  | Results per page.  |
| `query` | string | yes | Free text or Europe PMC query syntax, e.g. `furin cleavage site`, `"base editing" AND TITLE:mouse`, `AUTH:"Doudna JA"`, `GRANT_AGENCY:"Wellcome Trust"`, `MESH:"Alzheimer Disease"`. Use `*` to match everything and…  |
| `cursor` | string |  | `next_cursor` from the previous page. Repeat the same query, filters, sort and limit with it.  |
| `source` | array |  | Only these record sources, e.g. `["preprint"]`.  |
| `license` | string |  | Only articles under this licence. `commercial_reuse` is any of CC0, CC BY, CC BY-SA and CC BY-ND.  |
| `section` | string |  | Confine `query` to one part of the article: `title`, `title_abstract`, `body` (full text), or a full-text section: `introduction`, `methods`, `results`, `discussion`, `conclusions`, `figures`, `tables`,…  |
| `to_date` | string |  | Latest first-publication date: YYYY, YYYY-MM or YYYY-MM-DD, inclusive. Pattern: ^[0-9]{4}(-[0-9]{2}(-[0-9]{2})?)?$.  |
| `accession` | string |  | Only articles that mention this database accession, as Europe PMC text-mines them: a PDB ID (`6VXX`), UniProt accession (`P04637`), GEO series (`GSE2034`), ENA/GenBank accession, clinical-trial ID (`NCT04368728`), DOI…  |
| `from_date` | string |  | Earliest first-publication date: YYYY, YYYY-MM or YYYY-MM-DD. Pattern: ^[0-9]{4}(-[0-9]{2}(-[0-9]{2})?)?$.  |
| `open_access` | boolean |  | true: only open-access records; false: only records that are not.  |
| `full_text_only` | boolean |  | true: only articles whose full text `full_text` returns (open access in Europe PMC under a commercial-reuse licence).  |

## Details

The Europe PMC Search API queries life-science literature across PubMed/MEDLINE, full-text open-access papers, and preprints from servers like bioRxiv. It accepts free-text queries, fielded Europe PMC syntax, database accession numbers, and filters such as publication date ranges or section constraints. The endpoint returns matching article metadata including identifiers (PMID, PMCID, DOI), author lists, licensing terms, citation counts, and full-text availability.

### Use cases

- Find research papers and preprints mentioning specific biological accession codes like PDB IDs or UniProt accessions.
- Filter life-science literature to open-access records available under commercial reuse licenses.
- Restrict literature searches to specific article sections such as methods, results, or data availability.
- Identify recent preprints and journal articles related to emerging molecular mechanisms or viral features.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/europepmc/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "furin cleavage site"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `accession` | string | No | Only articles that mention this database accession, as Europe PMC text-mines them: a PDB ID (`6VXX`), UniProt accession (`P04637`), GEO series (`GSE2034`), ENA/GenBank accession, clinical-trial ID (`NCT04368728`), DOI of a dataset and others. |
| `cursor` | string | No | `next_cursor` from the previous page. Repeat the same query, filters, sort and limit with it. |
| `from_date` | string | No | Earliest first-publication date: YYYY, YYYY-MM or YYYY-MM-DD. Pattern: ^[0-9]{4}(-[0-9]{2}(-[0-9]{2})?)?$. |
| `full_text_only` | boolean | No | true: only articles whose full text `full_text` returns (open access in Europe PMC under a commercial-reuse licence). |
| `license` | string | No | Only articles under this licence. `commercial_reuse` is any of CC0, CC BY, CC BY-SA and CC BY-ND. |
| `limit` | number | No | Results per page. |
| `open_access` | boolean | No | true: only open-access records; false: only records that are not. |
| `query` | string | Yes | Free text or Europe PMC query syntax, e.g. `furin cleavage site`, `"base editing" AND TITLE:mouse`, `AUTH:"Doudna JA"`, `GRANT_AGENCY:"Wellcome Trust"`, `MESH:"Alzheimer Disease"`. Use `*` to match everything and narrow with filters. |
| `section` | string | No | Confine `query` to one part of the article: `title`, `title_abstract`, `body` (full text), or a full-text section: `introduction`, `methods`, `results`, `discussion`, `conclusions`, `figures`, `tables`, `supplementary`, `data_availability`, `acknowledgements` (exact spellings). Section searches match only articles whose full text Europe PMC holds. |
| `sort` | string | No | `relevance` (Europe PMC's ranking), `newest` (first publication date) or `most_cited`. |
| `source` | array<string> | No | Only these record sources, e.g. `["preprint"]`. |
| `to_date` | string | No | Latest first-publication date: YYYY, YYYY-MM or YYYY-MM-DD, inclusive. Pattern: ^[0-9]{4}(-[0-9]{2}(-[0-9]{2})?)?$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "attribution": {
    "terms_url": "https://www.ebi.ac.uk/about/terms-of-use",
    "text": "Europe PMC (https://europepmc.org), EMBL-EBI. Cite: Europe PMC in 2023, Nucleic Acids Research 52(D1):D1668-D1676 (2024), https://doi.org/10.1093/nar/gkad1085"
  },
  "europepmc_query": "furin cleavage site",
  "limit": 10,
  "next_cursor": "AoIIQZcbJSg1MzczNzgyMg==.10.fa8b73da4b9dade6",
  "observed_at_ms": 1797167818573,
  "offset": 0,
  "query": "furin cleavage site",
  "results": [
    {
      "authors": "Takada K, Yamahoki N, Mifsud JCO, Anzai I, Maemura T, Costa FB, Mesquita ETKC, Mioni MSR, S Lopes TJ, Kawaoka Y, Megid J, Holmes EC, Watanabe T.",
      "cited_by_count": 0,
      "doi": "10.1038/s41467-026-77599-6",
      "europepmc_url": "https://europepmc.org/article/MED/42838974",
      "full_text": "license_restricted",
      "id": "MED:42838974",
      "journal": "Nature communications",
      "license": {
        "commercial_reuse": false,
        "name": "CC BY-NC-ND"
      },
      "open_access": true,
      "pmcid": "PMC13642304",
      "pmid": "42838974",
      "publication_date": "2026-09-05",
      "publication_types": [
        "Research Support, Non-U.S. Gov't"
      ],
      "retracted": false,
      "source": "pubmed",
      "title": "A divergent betacoronavirus with a functional furin cleavage site in South American bats.",
      "year": 2026
    }
  ],
  "sort": "relevance",
  "total_count": 18770
}
```

### Response fields

| Field | Meaning |
|---|---|
| `total_count` | The total number of articles matching the search criteria across Europe PMC. |
| `next_cursor` | An opaque pagination cursor to provide in subsequent requests to retrieve the next page of results. |
| `europepmc_query` | The raw query string evaluated by Europe PMC after resolving input parameters. |
| `results[].id` | The Europe PMC record identifier, prefixed by source database (such as 'MED:' for PubMed or 'PPR:' for preprints). |
| `results[].full_text` | The full-text status of the document, such as 'available', 'license_restricted', or 'not_available'. |
| `results[].license.commercial_reuse` | Boolean flag indicating whether the document license permits commercial reuse (CC0, CC BY, CC BY-SA, or CC BY-ND). |
| `results[].publication_date` | The primary publication date formatted as YYYY-MM-DD, YYYY-MM, or YYYY. |
| `results[].publication_types[]` | An array of publication classifications, such as 'Journal Article', 'research-article', or 'Preprint'. |
| `results[].cited_by_count` | The total number of citations the record has received within Europe PMC. |
| `results[].retracted` | A boolean indicating whether the article has been formally retracted. |

### Notes

- Malformed search queries do not return API error statuses; instead, Europe PMC returns zero hits, with the processed query reflected in `europepmc_query`.
- To page through results, pass the string from `next_cursor` into the `cursor` request parameter alongside the original query parameters.
- Articles flagged with `full_text: "available"` can be fetched in full text via [europepmc/full-text](/apis/europepmc/full-text), while detailed metadata and text-mined entities can be retrieved using [europepmc/get](/apis/europepmc/get) and [europepmc/annotations](/apis/europepmc/annotations).
- Data comes from Europe PMC and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/europepmc/search.json`](../../../catalog/models/europepmc/search.json) · Store page: https://www.sandbase.ai/model/europepmc/search
