# Particle Suitability Guest API: pricing, parameters and code examples

`particle/suitability-guest` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.05 per call · **Modes:** sync

Use for what kind of shows a guest tends to appear on, in brand-safety terms.

## Pricing

- **$0.05 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/suitability-guest", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/suitability-guest', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/suitability-guest", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/suitability-guest", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/suitability-guest` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Person slug (recommended), the person's knowledge-graph entity slug, or the encoded person id.  |

## Details

This endpoint returns the brand-safety and suitability tier distribution across podcast shows a guest has appeared on, covering both lifetime and last 90-day timeframes, as well as commonly flagged categories. It requires a guest identifier such as a person slug, knowledge-graph entity slug, or encoded person ID. The data reflects show-level exposure rather than an assessment of the guest directly.

### Use cases

- Assess the brand-safety profile of shows a prospective podcast guest regularly appears on.
- Evaluate recent 90-day guest appearances against corporate advertising suitability guidelines.
- Identify sensitive or frequently flagged show categories associated with a guest's media circuit.
- Screen potential influencer or spokesperson partnerships for past exposure to high-risk show tiers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/suitability-guest" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Person slug (recommended), the person's knowledge-graph entity slug, or the encoded person id. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "8f42b10c933ae1d0e0e650dd8fef9629b098147ddeb7e82359916e89f92ebb31",
      "capability": "suitability/guest",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "alO2VwoFIIb",
      "feedbackToken": "v1.WyI4ZjQyYjEwYzkzM2FlMWQwZTBlNjUwZGQ4ZmVmOTYyOWIwOTgxNDdkZGViN2U4MjM1OTkxNmU4OWY5MmViYjMxIiwicGFydGljbGUiLCJzdWl0YWJpbGl0eS9ndWVzdCIsMTc5NzE4MDk4OV0.pMPJWY...",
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
      "providerRequestId": "f90ea24b-4889-4a51-a81d-30f4db1e4bfb"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List of response wrappers containing suitability analysis results or status details for the request. |
| `alexandria[].alexandriaId` | Unique hex-encoded tracking identifier assigned to the analysis task. |
| `alexandria[].capability` | The specific capability name executed by the provider, such as suitability/guest. |
| `alexandria[].error.code` | Machine-readable error string indicating the failure reason, such as not_found. |
| `alexandria[].error.message` | Plain-text explanation of the error and guidance on correcting the request. |
| `alexandria[].error.status` | Standard HTTP status code integer representing the error state. |
| `alexandria[].provider` | Name of the upstream data source handling the request, here particle. |
| `alexandria[].providerRequestId` | UUID generated by the provider to track the specific upstream request. |

### Notes

- The id parameter accepts a person slug (recommended), a knowledge-graph entity slug, or an encoded person ID; these can be obtained using [particle/people-guests](/apis/particle/people-guests) or search endpoints.
- Suitability metrics reflect the content ratings and flagged categories of the shows where the guest appeared, not the guest's personal speech.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/suitability-guest.json`](../../../catalog/models/particle/suitability-guest.json) · Store page: https://www.sandbase.ai/model/particle/suitability-guest
