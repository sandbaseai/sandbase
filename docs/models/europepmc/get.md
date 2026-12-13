# Europe PMC Get API: pricing, parameters and code examples

`europepmc/get` · data API · Europe PMC · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Read one paper's abstract and metadata, check whether it was retracted or has a published version, or find which grants funded it.

## Pricing

- **$0.01 per call** (USD)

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "5c4d7c44f70c4faaa12a115c01bace96f346bb8b38e5975a079f6c0125864f08",
      "capability": "publications/get",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: id: give `id` (PMID, PMCID, PPR ID, DOI or SOURCE:ID) or `url`",
        "status": 400
      },
      "feedbackRef": "aIE6lTNq6Lk",
      "feedbackToken": "v1.WyI1YzRkN2M0NGY3MGM0ZmFhYTEyYTExNWMwMWJhY2U5NmYzNDZiYjhiMzhlNTk3NWEwNzlmNmMwMTI1ODY0ZjA4IiwiZXVyb3BlcG1jLW9yZyIsInB1YmxpY2F0aW9ucy9nZXQiLDE3OTcxNjc3OTld.D...",
      "provider": "europepmc-org",
      "providerRequestId": "9ad566d5-c21c-46c8-8f1c-ffa1bec303b1",
      "workflowRunId": "9ad566d5-c21c-46c8-8f1c-ffa1bec303b1"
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
Machine-readable: [`catalog/models/europepmc/get.json`](../../../catalog/models/europepmc/get.json) · Store page: https://www.sandbase.ai/model/europepmc/get
