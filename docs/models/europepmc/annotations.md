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

This API retrieves text-mined biomedical entities—such as genes, proteins, diseases, chemicals, and accession numbers—and relational statements extracted from Europe PMC articles and mapped to standard database identifiers. Requests require an article identifier like a PMID, PMCID, or DOI, or a direct article URL. Results can be filtered by specific manuscript sections and entity or relationship types.

### Use cases

- Extract UniProt or PDB database accessions from an article's methods section to link literature directly to structural data.
- Harvest gene-disease, gene-drug, and disease-drug relationships to enrich biomedical knowledge graphs.
- Retrieve gene-function assertions to identify candidate protein mechanisms described in open-access literature.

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

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List containing execution outputs, provider tracking details, and status information for the annotation request. |
| `alexandria[].alexandriaId` | Unique internal identifier string assigned to the execution task. |
| `alexandria[].capability` | Name of the requested capability, formatted as publications/annotations. |
| `alexandria[].error.code` | Machine-readable error classification string indicating why the request was rejected. |
| `alexandria[].error.message` | Plain-text explanation describing missing required parameters or invalid input options. |
| `alexandria[].error.status` | HTTP status code associated with the error condition, represented as an integer. |
| `alexandria[].provider` | Source provider identifier for the annotation service (europepmc-org). |
| `alexandria[].workflowRunId` | UUID tracking the execution run of the backend workflow. |

### Notes

- You must supply either `id` (PMID, PMCID, preprint ID, DOI, or SOURCE:ID) or `url`; omitting both results in an `invalid_option` error.
- Use `sections` to restrict annotations to specific publication segments like `title`, `abstract`, or `methods`, and `types` to filter by categories like `genes_proteins` or `gene_disease`.
- For articles with non-commercial licenses, full-text sentence snippets outside the title and abstract are set to `text_withheld`, but entity mappings and IDs are retained.
- Article identifiers can be discovered via [europepmc/search](/apis/europepmc/search) or verified using [europepmc/get](/apis/europepmc/get).
- Data comes from Europe PMC and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/europepmc/annotations.json`](../../../catalog/models/europepmc/annotations.json) · Store page: https://www.sandbase.ai/model/europepmc/annotations
