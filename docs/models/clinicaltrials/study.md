# ClinicalTrials.gov Study API: pricing, parameters and code examples

`clinicaltrials/study` · data API · ClinicalTrials.gov · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

You have an NCT number (from search, a pasted clinicaltrials.gov/study URL or elsewhere) and need the full protocol, eligibility, locations, outcomes or posted results.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "clinicaltrials/study"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('clinicaltrials/study', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("clinicaltrials/study", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "clinicaltrials/study", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/clinicaltrials/study` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A clinicaltrials.gov/study/NCT... or classic ct2/show/NCT... URL. Mutually exclusive with nct_id. Pattern: ^https?://.  |
| `fields` | array |  | Field pieces to return (names from /api/v2/studies/metadata, e.g. StatusModule, IdentificationModule, EligibilityModule, ResultsSection). Default: every section except results.  |
| `nct_id` | string |  | NCT number, e.g. NCT05159778. Mutually exclusive with url. Pattern: ^[Nn][Cc][Tt][0-9]{8}$.  |
| `include_results` | boolean |  | Include resultsSection (posted results; can be megabytes) when fields is not given.  |

## Details

One study record by NCT number (GET /api/v2/studies/{nctId}). Returns the raw registry record (protocolSection, derivedSection, documentSection, annotationSection; resultsSection only when include_results is true) plus the status dates lifted out. Use fields to request a subset of module or field pieces (e.g. ["StatusModule"]) and keep the response small.

### When to use

You have an NCT number (from search, a pasted clinicaltrials.gov/study URL or elsewhere) and need the full protocol, eligibility, locations, outcomes or posted results.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/clinicaltrials/study" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `fields` | array<string> | No | Field pieces to return (names from /api/v2/studies/metadata, e.g. StatusModule, IdentificationModule, EligibilityModule, ResultsSection). Default: every section except results. |
| `include_results` | boolean | No | Include resultsSection (posted results; can be megabytes) when fields is not given. |
| `nct_id` | string | No | NCT number, e.g. NCT05159778. Mutually exclusive with url. Pattern: ^[Nn][Cc][Tt][0-9]{8}$. |
| `url` | string | No | A clinicaltrials.gov/study/NCT... or classic ct2/show/NCT... URL. Mutually exclusive with nct_id. Pattern: ^https?://. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "89fb55eaf79da7ce0569cea003632e98b6b6b77afdd39e5cf225db668f213a62",
      "capability": "clinical-trials/study",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: nct_id: give nct_id or url",
        "status": 400
      },
      "feedbackRef": "aG2oDFAJECQ",
      "feedbackToken": "v1.WyI4OWZiNTVlYWY3OWRhN2NlMDU2OWNlYTAwMzYzMmU5OGI2YjZiNzdhZmRkMzllNWNmMjI1ZGI2NjhmMjEzYTYyIiwiY2xpbmljYWx0cmlhbHMtZ292IiwiY2xpbmljYWwtdHJpYWxzL3N0dWR5IiwxNz...",
      "provider": "clinicaltrials-gov",
      "providerRequestId": "6b0085fb-e0e5-4de9-a5a2-9c89b8c388b7",
      "workflowRunId": "6b0085fb-e0e5-4de9-a5a2-9c89b8c388b7"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from ClinicalTrials.gov through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/clinicaltrials/study.json`](../../../catalog/models/clinicaltrials/study.json) · Store page: https://www.sandbase.ai/model/clinicaltrials/study
