# Particle Advertising Episode API: pricing, parameters and code examples

`particle/advertising-episode` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.05 per call · **Modes:** sync

Use for exactly who advertised in one episode, with the offer and where in the episode the read sits.

## Pricing

- **$0.05 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-episode", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-episode', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-episode", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-episode", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/advertising-episode` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Episode slug or id.  |

## Details

The Particle Advertising Episode API returns detected advertising spots within a podcast episode, detailing the sponsor, linked company, promotional offer, read type, and ad placement. Network cross-promotions are excluded from the results. It requires a single episode slug or ID as input.

### Use cases

- Verify which commercial sponsors purchased ad placements within a specific podcast episode.
- Extract promotional discount codes and special offer URLs read during an episode.
- Determine whether sponsor reads occurred during pre-roll, mid-roll, or post-roll segments.
- Distinguish host-read endorsements from pre-recorded ad spots across an episode's timeline.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-episode" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Episode slug or id. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "8bd36196525bedaf31ccc9adbc88fe13c4768c3357186cb000e63712ecc062d0",
      "capability": "advertising/episode",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "aiPLt--A9WG",
      "feedbackToken": "v1.WyI4YmQzNjE5NjUyNWJlZGFmMzFjY2M5YWRiYzg4ZmUxM2M0NzY4YzMzNTcxODZjYjAwMGU2MzcxMmVjYzA2MmQwIiwicGFydGljbGUiLCJhZHZlcnRpc2luZy9lcGlzb2RlIiwxNzk3MTgwOTU0XQ.hjQ...",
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
      "providerRequestId": "6324c9a9-ac74-430d-adc3-b0920bc2f7ee"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List of execution result objects containing response data or error details. |
| `alexandria[].alexandriaId` | A unique internal identifier string assigned to this specific execution request. |
| `alexandria[].capability` | The name of the platform capability executed, in this case 'advertising/episode'. |
| `alexandria[].provider` | The data provider processing the request. |
| `alexandria[].providerRequestId` | The unique request tracking identifier returned by the provider. |
| `alexandria[].error.code` | Standard error code string indicating the failure reason, such as 'not_found'. |
| `alexandria[].error.message` | A human-readable explanation of the error and instructions to resolve it. |
| `alexandria[].error.status` | The HTTP status code associated with the error response, such as 404. |

### Notes

- Valid episode IDs and slugs should be obtained via [particle/podcasts-episodes-search](/apis/particle/podcasts-episodes-search) before querying this endpoint.
- Internal network promos and house announcements are intentionally omitted from detected ad spots.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-episode.json`](../../../catalog/models/particle/advertising-episode.json) · Store page: https://www.sandbase.ai/model/particle/advertising-episode
