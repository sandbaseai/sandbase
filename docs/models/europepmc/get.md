# Europe PMC Get API: pricing, parameters and code examples

`europepmc/get` · data API · Europe PMC · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Read one paper's abstract and metadata, check whether it was retracted or has a published version, or find which grants funded it.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "europepmc/get"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('europepmc/get', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("europepmc/get", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "europepmc/get", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/europepmc/get` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string |  | PMID (`9500320`), PMCID (`PMC3257301`), Europe PMC preprint ID (`PPR1105504`), DOI (`10.1371/journal.ppat.1002485`, also `doi:...`) or a SOURCE:ID from `search`. Give `id` or `url`.  |
| `url` | string |  | An article URL instead of `id`: europepmc.org (`/article/MED/9500320`, `/abstract/MED/...`, `/articles/PMC3257301`), pubmed.ncbi.nlm.nih.gov, pmc.ncbi.nlm.nih.gov, doi.org, biorxiv.org or medrxiv.org.  |

## Details

One Europe PMC record by PMID, PMCID, Europe PMC preprint ID, DOI or article URL (europepmc.org, PubMed, PMC, doi.org, bioRxiv, medRxiv): title, authors with ORCID iDs and affiliations, journal or preprint server with volume, issue and pages, publication date and types, the abstract, keywords, MeSH terms, chemicals, funding grants, the licence and whether `full_text` can return the text, full-text links (Europe PMC, publisher, DOI), citation count, retraction status, and linked records: a preprint's published version, an article's preprint, retraction notices, errata and comments. A DOI resolves to the Europe PMC record that carries it. Unknown identifiers are `not_found`.

### When to use

Read one paper's abstract and metadata, check whether it was retracted or has a published version, or find which grants funded it. Use the `id` from `search` or any PMID, PMCID, PPR ID or DOI the user gives.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/europepmc/get" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | No | PMID (`9500320`), PMCID (`PMC3257301`), Europe PMC preprint ID (`PPR1105504`), DOI (`10.1371/journal.ppat.1002485`, also `doi:...`) or a SOURCE:ID from `search`. Give `id` or `url`. |
| `url` | string | No | An article URL instead of `id`: europepmc.org (`/article/MED/9500320`, `/abstract/MED/...`, `/articles/PMC3257301`), pubmed.ncbi.nlm.nih.gov, pmc.ncbi.nlm.nih.gov, doi.org, biorxiv.org or medrxiv.org. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "abstract": "Like many organisms the fungal pathogen Candida albicans senses changes in the environmental CO(2) concentration. This response involves two major proteins: ...",
  "attribution": {
    "terms_url": "https://www.ebi.ac.uk/about/terms-of-use",
    "text": "Europe PMC (https://europepmc.org), EMBL-EBI. Cite: Europe PMC in 2023, Nucleic Acids Research 52(D1):D1668-D1676 (2024), https://doi.org/10.1093/nar/gkad1085"
  },
  "author_count": 12,
  "authors": [
    {
      "affiliations": [
        "School of Biosciences, University of Kent, Canterbury, United Kingdom."
      ],
      "name": "Cottier F",
      "orcid": null
    }
  ],
  "chemicals": [
    {
      "name": "YTA12 protein, S cerevisiae",
      "registry_number": "EC 3.6.1.-"
    }
  ],
  "cited_by_count": 47,
  "database_links": [],
  "doi": "10.1371/journal.ppat.1002485",
  "europepmc_url": "https://europepmc.org/article/MED/22253597",
  "full_text": "available",
  "full_text_links": [
    {
      "availability": "Subscription required",
      "format": "doi",
      "site": "DOI",
      "url": "https://doi.org/10.1371/journal.ppat.1002485"
    }
  ],
  "grants": [
    {
      "agency": "NIAID NIH HHS",
      "grant_id": "R21 AI071134"
    }
  ],
  "has_references": true,
  "id": "MED:22253597",
  "journal": {
    "abbreviation": "PLoS Pathog",
    "essn": "1553-7374",
    "issn": "1553-7366",
    "issue": "1",
    "pages": "e1002485",
    "title": "PLoS pathogens",
    "volume": "8"
  },
  "keywords": [],
  "language": "eng",
  "license": {
    "commercial_reuse": true,
    "name": "CC BY"
  },
  "mesh_terms": [
    {
      "descriptor": "Phagosomes",
      "major_topic": false,
      "qualifiers": [
        "genetics"
      ]
    }
  ],
  "observed_at_ms": 1792530588071,
  "open_access": true,
  "pmcid": "PMC3257301",
  "pmid": "22253597",
  "publication_date": "2012-01-12",
  "publication_types": [
    "Research Support, Non-U.S. Gov't"
  ],
  "publisher": null,
  "related": [],
  "retracted": false,
  "source": "pubmed",
  "text_mined_accession_types": [],
  "title": "The bZIP transcription factor Rca1p is a central regulator of a novel CO₂ sensing pathway in yeast.",
  "version": null,
  "year": 2012
}
```

### Notes

- Data comes from Europe PMC and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/europepmc/get.json`](../../../catalog/models/europepmc/get.json) · Store page: https://www.sandbase.ai/model/europepmc/get
