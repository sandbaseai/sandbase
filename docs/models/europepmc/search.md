# Europe PMC Search API: pricing, parameters and code examples

`europepmc/search` · data API · Europe PMC · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Start here to find papers or preprints on a topic, method, gene, dataset or grant, then call `get` for the abstract and full record, `annotations` for the genes, diseases, chemicals and accessions text-mined from an…

## Pricing

- **$0.01 per call** (USD)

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

Search Europe PMC, EMBL-EBI's life-science literature database: PubMed/MEDLINE abstracts, PMC and Europe PMC open-access full text, preprints (bioRxiv, medRxiv, Research Square, SSRN and others), Agricola, patents, theses and NHS evidence. `query` takes free text or Europe PMC syntax (`TITLE:`, `AUTH:`, `ABSTRACT:`, `METHODS:`, `MESH:`, `GRANT_AGENCY:`, `JOURNAL:`, quoted phrases, AND/OR/NOT). Unlike PubMed, a query also matches the full text of open-access articles and preprints, and `section` confines it to one part such as methods, figures, tables or data availability. Filters: `accession` (articles citing a database accession such as a PDB, UniProt, GEO or clinical-trial ID), `source` (only preprints, say), `open_access`, `license`, `full_text_only` (articles `full_text` can return) and a first-publication date range. Each result has the Europe PMC ID, PMID, PMCID, DOI, title, authors, journal or preprint server, year, publication types, licence with a commercial-reuse flag, full-text availability, citation count and retraction flag. `total_count` is the full hit count and `next_cursor` pages onward. Europe PMC answers a malformed query with zero hits, not an error; `europepmc_query` shows exactly what was sent.

### When to use

Start here to find papers or preprints on a topic, method, gene, dataset or grant, then call `get` for the abstract and full record, `annotations` for the genes, diseases, chemicals and accessions text-mined from an article, or `full_text` when a result's `full_text` is `available`. Use `source: ["preprint"]` for preprints and `accession` for papers that use a given structure or dataset.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "attribution": {
    "terms_url": "https://www.ebi.ac.uk/about/terms-of-use",
    "text": "Europe PMC (https://europepmc.org), EMBL-EBI. Cite: Europe PMC in 2023, Nucleic Acids Research 52(D1):D1668-D1676 (2024), https://doi.org/10.1093/nar/gkad1085"
  },
  "europepmc_query": "AlphaFold protein structure prediction",
  "limit": 3,
  "next_cursor": "AoJdpQQoNDYxMTAwNTE=.3.e02ead8d1cb13b51",
  "observed_at_ms": 1792530586466,
  "offset": 0,
  "query": "AlphaFold protein structure prediction",
  "results": [
    {
      "authors": "Jumper J, Evans R, Pritzel A, Green T, Figurnov M, Ronneberger O, Tunyasuvunakool K, Bates R, Žídek A, Potapenko A, Bridgland A, Meyer C, Kohl SAA, Ballard A...",
      "cited_by_count": 37040,
      "doi": "10.1038/s41586-021-03819-2",
      "europepmc_url": "https://europepmc.org/article/MED/34265844",
      "full_text": "available",
      "id": "MED:34265844",
      "journal": "Nature",
      "license": {
        "commercial_reuse": true,
        "name": "CC BY"
      },
      "open_access": true,
      "pmcid": "PMC8371605",
      "pmid": "34265844",
      "publication_date": "2021-07-15",
      "publication_types": [
        "Research Support, Non-U.S. Gov't"
      ],
      "retracted": false,
      "source": "pubmed",
      "title": "Highly accurate protein structure prediction with AlphaFold.",
      "year": 2021
    }
  ],
  "sort": "most_cited",
  "total_count": 21189
}
```

### Notes

- Data comes from Europe PMC through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/europepmc/search.json`](../../../catalog/models/europepmc/search.json) · Store page: https://www.sandbase.ai/model/europepmc/search
