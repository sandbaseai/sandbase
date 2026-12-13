# Europe PMC Annotations API: pricing, parameters and code examples

`europepmc/annotations` · data API · Europe PMC · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

After `search` or `get`, to list the genes, diseases, chemicals, organisms or accessions an article discusses with machine-readable IDs, e.g.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "europepmc/annotations"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('europepmc/annotations', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("europepmc/annotations", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "europepmc/annotations", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/europepmc/annotations` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string |  | PMID (`9500320`), PMCID (`PMC3257301`), Europe PMC preprint ID (`PPR1105504`), DOI (`10.1371/journal.ppat.1002485`, also `doi:...`) or a SOURCE:ID from `search`. Give `id` or `url`.  |
| `url` | string |  | An article URL instead of `id`: europepmc.org (`/article/MED/9500320`, `/abstract/MED/...`, `/articles/PMC3257301`), pubmed.ncbi.nlm.nih.gov, pmc.ncbi.nlm.nih.gov, doi.org, biorxiv.org or medrxiv.org.  |
| `limit` | number |  | Most entities, and most relationships, returned.  |
| `types` | array |  | Annotation types to return; all when omitted. `gene_disease`, `gene_drug`, `disease_drug` and `gene_function` are relationships.  |
| `sections` | array |  | Only annotations located in these sections (exact spellings: `title`, `abstract`, `introduction`, `methods`, `results`, `discussion`, `conclusions`, `figures`, `tables`, `supplementary`, `acknowledgements`,…  |

## Details

Text-mined annotations of one article from the Europe PMC annotations platform (SciLite): the genes and proteins, diseases, chemicals, organisms, GO terms, experimental methods and database accession numbers named in it, each grounded to a database identifier (UniProt, NCBI Taxonomy, ChEBI, GO, UMLS, EFO, PDB, ENA and others), plus gene-disease, gene-drug and disease-drug relationships (Open Targets) and gene-function statements (SIB). Entities are merged per identifier with a mention count, the matched spellings, the sections they occur in and one example in context, sorted by mentions; relationships keep the sentence that states them. Coverage is the abstract for every article and the body for open-access full text. For an article whose licence does not allow commercial reuse, sentences and context from outside the title and abstract are left out (`text_withheld`) while entities and identifiers stay. Europe PMC posts annotations as public domain.

### When to use

After `search` or `get`, to list the genes, diseases, chemicals, organisms or accessions an article discusses with machine-readable IDs, e.g. to pass UniProt accessions to a protein database or PDB IDs to a structure database. Filter with `types` and `sections` (e.g. only `methods`).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/europepmc/annotations" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | No | PMID (`9500320`), PMCID (`PMC3257301`), Europe PMC preprint ID (`PPR1105504`), DOI (`10.1371/journal.ppat.1002485`, also `doi:...`) or a SOURCE:ID from `search`. Give `id` or `url`. |
| `limit` | number | No | Most entities, and most relationships, returned. |
| `sections` | array<string> | No | Only annotations located in these sections (exact spellings: `title`, `abstract`, `introduction`, `methods`, `results`, `discussion`, `conclusions`, `figures`, `tables`, `supplementary`, `acknowledgements`, `references`, `other`); annotations without a location are then left out. |
| `types` | array<string> | No | Annotation types to return; all when omitted. `gene_disease`, `gene_drug`, `disease_drug` and `gene_function` are relationships. |
| `url` | string | No | An article URL instead of `id`: europepmc.org (`/article/MED/9500320`, `/abstract/MED/...`, `/articles/PMC3257301`), pubmed.ncbi.nlm.nih.gov, pmc.ncbi.nlm.nih.gov, doi.org, biorxiv.org or medrxiv.org. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "93925f832af0599cf586b827208dc89226e7148c1010809c5a2afb07b2a05c7b",
      "capability": "publications/annotations",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: id: give `id` (PMID, PMCID, PPR ID, DOI or SOURCE:ID) or `url`",
        "status": 400
      },
      "feedbackRef": "aZdASUYIJME",
      "feedbackToken": "v1.WyI5MzkyNWY4MzJhZjA1OTljZjU4NmI4MjcyMDhkYzg5MjI2ZTcxNDhjMTAxMDgwOWM1YTJhZmIwN2IyYTA1YzdiIiwiZXVyb3BlcG1jLW9yZyIsInB1YmxpY2F0aW9ucy9hbm5vdGF0aW9ucyIsMTc5Nz...",
      "provider": "europepmc-org",
      "providerRequestId": "11f01c0c-cb12-42c1-8298-063e61f22a4e",
      "workflowRunId": "11f01c0c-cb12-42c1-8298-063e61f22a4e"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from Europe PMC through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/europepmc/annotations.json`](../../../catalog/models/europepmc/annotations.json) · Store page: https://www.sandbase.ai/model/europepmc/annotations
