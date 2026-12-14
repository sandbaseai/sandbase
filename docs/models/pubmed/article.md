# PubMed Article API: pricing, parameters and code examples

`pubmed/article` · data API · PubMed · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

After `search` or `resolve_ids`, to read the abstract, MeSH indexing, affiliations, funding or references of one article.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pubmed/article"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pubmed/article', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("pubmed/article", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "pubmed/article", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/pubmed/article` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string |  | Alias of `pmid`. A number is accepted.  |
| `url` | string |  | PubMed article URL, e.g. `https://pubmed.ncbi.nlm.nih.gov/37742320/`. Exactly one of `pmid` and `url`.  |
| `pmid` | string |  | PubMed identifier, digits only (e.g. `37742320`). A number is accepted. `id` is an alias.  |
| `include_references` | boolean |  | Include the reference list (`references`); false returns `reference_count` only.  |

## Details

One PubMed record in full from NCBI E-utilities efetch XML (ep-19): title, abstract (plain text plus labelled sections for structured abstracts), authors with affiliations and ORCID, journal and issue, publication date and history, language, publication types, MeSH headings with qualifiers and major-topic flags, keywords, chemicals, grants, conflict-of-interest statement, identifiers (PMID, DOI, PMCID, PII) and the reference list with PMIDs where PubMed has them. NCBI Bookshelf records (GeneReviews, StatPearls, LiverTox, LactMed chapters and whole books) return the same shape with the journal fields null plus a `book` object (book title, NBK accession, publisher, editors). Accepts a PMID (`id` is an alias, and a number is accepted) or a `pubmed.ncbi.nlm.nih.gov/{pmid}/` URL. An unknown PMID is `not_found`. Unknown options are rejected by name.

### When to use

After `search` or `resolve_ids`, to read the abstract, MeSH indexing, affiliations, funding or references of one article.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pubmed/article" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | No | Alias of `pmid`. A number is accepted. |
| `include_references` | boolean | No | Include the reference list (`references`); false returns `reference_count` only. |
| `pmid` | string | No | PubMed identifier, digits only (e.g. `37742320`). A number is accepted. `id` is an alias. |
| `url` | string | No | PubMed article URL, e.g. `https://pubmed.ncbi.nlm.nih.gov/37742320/`. Exactly one of `pmid` and `url`. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "abstract": "In the past 20 years, sequencing technologies have led to easy access to genomic data from nonmodel organisms in all biological realms. Insect genetic manipu...",
  "abstract_sections": [
    {
      "label": null,
      "text": "In the past 20 years, sequencing technologies have led to easy access to genomic data from nonmodel organisms in all biological realms. Insect genetic manipu..."
    }
  ],
  "authors": [
    {
      "affiliations": [
        "Department of Entomology, Center for Infectious Disease Dynamics, and the Huck Institutes of the Life Sciences, Pennsylvania State University, University Par..."
      ],
      "collective_name": null,
      "fore_name": "Gerard",
      "initials": "G",
      "last_name": "Terradas",
      "orcid": null
    }
  ],
  "chemicals": [],
  "citation_status": "MEDLINE",
  "coi_statement": "J.L.R. has applied for patent protection on the ReMOT Control technology.",
  "copyright": "© The Author(s) 2023. Published by Oxford University Press on behalf of the Society for Integrative and Comparative Biology.",
  "grants": [
    {
      "acronym": "AI",
      "agency": "NIAID NIH HHS",
      "country": "United States",
      "grant_id": "R21 AI111175"
    }
  ],
  "history": [
    {
      "date": "2023-02-28",
      "status": "received"
    }
  ],
  "identifiers": {
    "doi": "10.1093/icb/icad123",
    "mid": null,
    "pii": "7281718",
    "pmcid": "PMC10755176",
    "pmid": "37742320"
  },
  "journal": {
    "country": "England",
    "iso_abbreviation": "Integr Comp Biol",
    "issn": "1557-7023",
    "issn_linking": "1540-7063",
    "issue": "6",
    "nlm_unique_id": "101152341",
    "pages": "1550-1563",
    "title": "Integrative and comparative biology",
    "volume": "63"
  },
  "keywords": [],
  "languages": [
    "eng"
  ],
  "mesh_headings": [
    {
      "descriptor": "Female",
      "major_topic": false,
      "qualifiers": [],
      "ui": "D005260"
    }
  ],
  "observed_at_ms": 1790282887946,
  "pmid": "37742320",
  "pub_date": {
    "day": 29,
    "display": "2023 Dec 29",
    "medline_date": null,
    "month": "Dec",
    "year": 2023
  },
  "publication_status": "ppublish",
  "publication_types": [
    "Review"
  ],
  "reference_count": 103,
  "references": [],
  "title": "The Development and Expansion of in vivo Germline Editing Technologies in Arthropods: Receptor-Mediated Ovary Transduction of Cargo (ReMOT Control) and Beyond.",
  "url": "https://pubmed.ncbi.nlm.nih.gov/37742320/"
}
```

### Notes

- Data comes from PubMed and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pubmed/article.json`](../../../catalog/models/pubmed/article.json) · Store page: https://www.sandbase.ai/model/pubmed/article
