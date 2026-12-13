# Particle People Guest API: pricing, parameters and code examples

`particle/people-guest` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.03 per call · **Modes:** sync

Use when the question is about someone as a podcast guest: how often they appear, where, and since when.

## Pricing

- **$0.03 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/people-guest", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/people-guest', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/people-guest", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/people-guest", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/people-guest` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Person slug (recommended), the person's knowledge-graph entity slug, or the encoded person id.  |

## Details

This API retrieves lifetime podcast statistics and profile metrics for an individual guest, including total appearances, distinct shows, speaking duration, appearance date ranges, and primary shows. It requires a single identifier parameter, which accepts a person slug, entity slug, or encoded person ID.

### Use cases

- Evaluating an individual's historical podcast guest appearances and cumulative speaking time before booking an interview.
- Identifying the specific shows and networks where a commentator or executive appears most frequently.
- Analyzing a guest's historical exposure across different suitability and bias tiers.
- Tracking when a guest made their first and most recent podcast appearances.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/people-guest" \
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
      "alexandriaId": "681ae09d936bc8d3c9082ea7136c2d51ce3a996f73cd5f1b9e22bcb16d8d1935",
      "capability": "people/guest",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "aTyE7EnU8Vj",
      "feedbackToken": "v1.WyI2ODFhZTA5ZDkzNmJjOGQzYzkwODJlYTcxMzZjMmQ1MWNlM2E5OTZmNzNjZDVmMWI5ZTIyYmNiMTZkOGQxOTM1IiwicGFydGljbGUiLCJwZW9wbGUvZ3Vlc3QiLDE3OTcxODA5MjBd.58zJAAwowvG_g...",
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
      "providerRequestId": "fb6978ce-be30-4df5-aeee-194f9b070144"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique 64-character hexadecimal identifier for the query transaction record. |
| `alexandria[].capability` | The platform operation executed, set to people/guest. |
| `alexandria[].error.code` | Machine-readable error identifier string, such as not_found when an ID does not match. |
| `alexandria[].error.message` | Human-readable explanation of why the query failed and how to resolve it. |
| `alexandria[].error.status` | Numeric HTTP status code representing the error state, such as 404. |
| `alexandria[].feedbackRef` | Short reference string used to track and report issues with this specific query. |
| `alexandria[].provider` | Name of the upstream data service that handled the request. |
| `alexandria[].providerRequestId` | UUID assigned by the provider to trace the request execution. |

### Notes

- The id parameter accepts a person slug (recommended), a knowledge-graph entity slug, or an encoded person ID.
- If an invalid or unrecognized ID is provided, the API returns an error object with status 404 instead of an empty record.
- To retrieve the chronological list of individual episodes rather than aggregated statistics, use [particle/people-guest-appearances](/apis/particle/people-guest-appearances).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/people-guest.json`](../../../catalog/models/particle/people-guest.json) · Store page: https://www.sandbase.ai/model/particle/people-guest
