# Europe PMC Full Text API: pricing, parameters and code examples

`europepmc/full-text` · data API · Europe PMC · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Read an article's methods, results or data-availability statement when `search` or `get` shows `full_text: available`.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "europepmc/full-text"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('europepmc/full-text', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("europepmc/full-text", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "europepmc/full-text", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/europepmc/full-text` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string |  | PMID (`9500320`), PMCID (`PMC3257301`), Europe PMC preprint ID (`PPR1105504`), DOI (`10.1371/journal.ppat.1002485`, also `doi:...`) or a SOURCE:ID from `search`. Give `id` or `url`.  |
| `url` | string |  | An article URL instead of `id`: europepmc.org (`/article/MED/9500320`, `/abstract/MED/...`, `/articles/PMC3257301`), pubmed.ncbi.nlm.nih.gov, pmc.ncbi.nlm.nih.gov, doi.org, biorxiv.org or medrxiv.org.  |
| `sections` | array |  | Parts to return: `abstract`, `introduction`, `methods`, `results`, `discussion`, `conclusions`, `data_availability`, `acknowledgements`, `supplementary`, `other`, `figures`, `tables` (common spellings and headings such…  |
| `max_chars` | number |  | Most characters of text returned across the abstract, sections, captions and tables, in that order; `truncated` says when the cap was hit.  |

## Details

This API retrieves parsed plain-text full content, figure captions, and structured tables from open-access Europe PMC articles and preprints. Requests require an article identifier such as a PMID, PMCID, DOI, or preprint ID, or a supported direct URL. Output can be filtered to specific manuscript sections and truncated by character limits.

### Use cases

- Extracting methodology sections to evaluate experimental protocols and reagent details.
- Retrieving data availability statements to locate associated repositories and accession codes.
- Parsing tables as structured rows of cells for systematic data extraction pipelines.
- Fetching figure captions and discussion sections for specialized biomedical text mining.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/europepmc/full-text" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | No | PMID (`9500320`), PMCID (`PMC3257301`), Europe PMC preprint ID (`PPR1105504`), DOI (`10.1371/journal.ppat.1002485`, also `doi:...`) or a SOURCE:ID from `search`. Give `id` or `url`. |
| `max_chars` | number | No | Most characters of text returned across the abstract, sections, captions and tables, in that order; `truncated` says when the cap was hit. |
| `sections` | array<string> | No | Parts to return: `abstract`, `introduction`, `methods`, `results`, `discussion`, `conclusions`, `data_availability`, `acknowledgements`, `supplementary`, `other`, `figures`, `tables` (common spellings and headings such as `Materials and Methods` are accepted). Omit for the whole article (abstract, every section, figures and tables). When the article has no section of a requested kind, `message` names its parts and the output carries a `section_absent` warning. |
| `url` | string | No | An article URL instead of `id`: europepmc.org (`/article/MED/9500320`, `/abstract/MED/...`, `/articles/PMC3257301`), pubmed.ncbi.nlm.nih.gov, pmc.ncbi.nlm.nih.gov, doi.org, biorxiv.org or medrxiv.org. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "9c92cc00086114bb84e75e7f199acc4742b5890bc535e5e6e19a9054d505ee3e",
      "capability": "publications/full_text",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: id: give `id` (PMID, PMCID, PPR ID, DOI or SOURCE:ID) or `url`",
        "status": 400
      },
      "feedbackRef": "aj-SaLcuS38",
      "feedbackToken": "v1.WyI5YzkyY2MwMDA4NjExNGJiODRlNzVlN2YxOTlhY2M0NzQyYjU4OTBiYzUzNWU1ZTZlMTlhOTA1NGQ1MDVlZTNlIiwiZXVyb3BlcG1jLW9yZyIsInB1YmxpY2F0aW9ucy9mdWxsX3RleHQiLDE3OTcxNj...",
      "provider": "europepmc-org",
      "providerRequestId": "28c5a232-8621-4213-8346-5e982885b435",
      "workflowRunId": "28c5a232-8621-4213-8346-5e982885b435"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria` | Array containing execution results and metadata for the requested publication full-text query. |
| `alexandria[].alexandriaId` | Unique internal identifier string assigned to this specific execution result. |
| `alexandria[].capability` | The specific API capability executed, represented here as 'publications/full_text'. |
| `alexandria[].error` | An object detailing any validation or processing error encountered during the call. |
| `alexandria[].error.code` | Machine-readable status code describing the error category, such as 'invalid_option'. |
| `alexandria[].error.message` | Human-readable explanation of why the request failed or what required parameters were omitted. |
| `alexandria[].error.status` | Standard HTTP status code representing the error state, such as 400. |
| `alexandria[].provider` | Identifier string for the source organization providing the data, such as 'europepmc-org'. |
| `alexandria[].workflowRunId` | UUID string identifying the specific execution run of the request workflow. |

### Notes

- You must supply either an `id` (PMID, PMCID, PPR ID, DOI, or SOURCE:ID) or an article `url`; omitting both results in a 400 `invalid_option` error.
- Full text is returned only for articles under CC0, CC BY, CC BY-SA, or CC BY-ND licenses; others return empty text with an availability status of `license_restricted` or `not_available`.
- You can verify if full text is available or inspect citation metadata first using [europepmc/get](/apis/europepmc/get) or [europepmc/search](/apis/europepmc/search).
- Data comes from Europe PMC and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/europepmc/full-text.json`](../../../catalog/models/europepmc/full-text.json) · Store page: https://www.sandbase.ai/model/europepmc/full-text
