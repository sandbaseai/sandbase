# Particle Suitability Show API: pricing, parameters and code examples

`particle/suitability-show` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.05 per call · **Modes:** sync

Use for whether a show is safe to advertise on and in which categories it is exposed, with the evidence.

## Pricing

- **$0.05 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/suitability-show", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/suitability-show', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/suitability-show", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/suitability-show", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/suitability-show` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404.  |
| `include` | string |  | Optional sections, comma-separated: trend for the comparison against the prior assessment, history for the list of prior assessments.  |

## Details

The Particle Suitability Show API returns the latest brand-suitability assessment for a podcast, including overall suitability tiers, category-level prevalence, treatment across 12 categories, and evidence excerpts. It accepts a podcast slug, a Particle ID, or an Apple collection ID, with optional flags to include historical trends and prior assessments. If a show has not yet been analyzed or the ID is invalid, the API returns a 404 error.

### Use cases

- Verify whether a specific podcast meets brand safety criteria before committing ad spend.
- Examine concrete transcript evidence and context behind a show's risk classification across 12 sensitive categories.
- Track shifts in a podcast's safety tier over time using historical suitability comparisons.
- Filter out podcasts that exhibit high prevalence in specific sensitive topic categories from media plans.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/suitability-show" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404. |
| `include` | string | No | Optional sections, comma-separated: trend for the comparison against the prior assessment, history for the list of prior assessments. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "0880a7a957069c1d3cc8f98176c3dabf3eb2ad2b5727dda9cb4a3be91125d199",
      "capability": "suitability/show",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "aFA1TG5dpOP",
      "feedbackToken": "v1.WyIwODgwYTdhOTU3MDY5YzFkM2NjOGY5ODE3NmMzZGFiZjNlYjJhZDJiNTcyN2RkYTljYjRhM2JlOTExMjVkMTk5IiwicGFydGljbGUiLCJzdWl0YWJpbGl0eS9zaG93IiwxNzk3MTgwOTg4XQ.VsovlI6...",
      "nextStep": {
        "ifNotFound": {
          "call": {
            "capability": "report-missing-data",
            "options": {
              "need": "<exactly what data you needed>",
              "tried": [
                {
                  "input": "<exactly what you asked it>",
                  "outcome": "<what came back, or how it failed>",
                  "used": "<what you used>"
                }
              ]
            },
            "provider": "firecrawl"
          },
          "note": "If you have already tried everything you could to find this data and still could not find it, you can report it with firecrawl/report-missing-data. It is free."
        }
      },
      "provider": "particle",
      "providerRequestId": "7ee5e1d6-1b90-4548-acd5-c4fc9047e363"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List containing the provider response metadata and operation results. |
| `alexandria[].capability` | The capability or endpoint executed by the provider, such as suitability/show. |
| `alexandria[].error.code` | Short machine-readable error string indicating the failure reason, such as not_found. |
| `alexandria[].error.message` | Human-readable explanation of why the lookup failed. |
| `alexandria[].error.status` | HTTP status code associated with the error response, such as 404. |
| `alexandria[].feedbackRef` | Reference code used to track provider execution feedback. |
| `alexandria[].provider` | Name of the upstream data provider that processed the assessment request. |
| `alexandria[].providerRequestId` | UUID generated by the provider for tracing the request. |

### Notes

- Valid podcast slugs and IDs must be obtained from discovery endpoints like [particle/podcasts-search](/apis/particle/podcasts-search); constructed slugs will result in a 404 not_found error.
- You can append 'trend' or 'history' to the 'include' parameter to fetch comparative differences against previous assessments or past assessment logs.
- For evaluating safety across an entire podcast network, use [particle/suitability-publisher](/apis/particle/suitability-publisher).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/suitability-show.json`](../../../catalog/models/particle/suitability-show.json) · Store page: https://www.sandbase.ai/model/particle/suitability-show
