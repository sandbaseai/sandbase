# Particle Advertising Sponsor API: pricing, parameters and code examples

`particle/advertising-sponsor` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.05 per call · **Modes:** sync

Use to find who is buying advertising, or to go from a sponsor back to the company paying for it.

## Pricing

- **$0.05 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-sponsor", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-sponsor', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-sponsor", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-sponsor", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/advertising-sponsor` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Sponsor id, or a company slug, domain, or id: a company reference aggregates across every sponsor linked to it.  |
| `since` | string |  | Only episodes published on or after this ISO 8601 date or date-time.  |
| `until` | string |  | Only episodes published before this ISO 8601 date or date-time. A bare date covers that whole UTC day.  |

## Details

This endpoint returns profile and performance metrics for a single podcast advertising sponsor, including the affiliated parent company, ad count, show reach, and episode reach. It requires a sponsor identifier, company ID, slug, or domain via the id parameter. Users can optionally constrain the measurement window using ISO 8601 publication dates.

### Use cases

- Identify the parent company funding a specific podcast advertising campaign.
- Measure total podcast ad volume, episode reach, and show reach for a brand across a defined date range.
- Aggregate advertising metrics across all subsidiary sponsors linked to a single company domain.
- Verify whether a brand is actively purchasing podcast ad placements before pitching sponsorship opportunities.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-sponsor" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Sponsor id, or a company slug, domain, or id: a company reference aggregates across every sponsor linked to it. |
| `since` | string | No | Only episodes published on or after this ISO 8601 date or date-time. |
| `until` | string | No | Only episodes published before this ISO 8601 date or date-time. A bare date covers that whole UTC day. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "7e5f069733d26e7a258dc7962011c90232093758d30d89898871cbe5d21832d7",
      "capability": "advertising/sponsor",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "aKk4mlLf0L_",
      "feedbackToken": "v1.WyI3ZTVmMDY5NzMzZDI2ZTdhMjU4ZGM3OTYyMDExYzkwMjMyMDkzNzU4ZDMwZDg5ODk4ODcxY2JlNWQyMTgzMmQ3IiwicGFydGljbGUiLCJhZHZlcnRpc2luZy9zcG9uc29yIiwxNzk3MTgwOTI3XQ.fzv...",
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
      "providerRequestId": "fbabb43e-07fa-4894-b681-f8638f8102af"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique 64-character hexadecimal identifier for the query execution. |
| `alexandria[].capability` | Name of the executed capability, returning advertising/sponsor. |
| `alexandria[].error.code` | Machine-readable error code if the request cannot be completed, such as not_found. |
| `alexandria[].error.message` | Human-readable description of the error explaining why the lookup failed. |
| `alexandria[].error.status` | Standard HTTP numeric response status code, such as 404. |
| `alexandria[].providerRequestId` | UUID assigned to trace the request within the provider system. |

### Notes

- The id parameter accepts a sponsor ID, company slug, domain name, or company ID; passing a company reference aggregates metrics across all sponsors linked to it.
- Date window parameters (since and until) require ISO 8601 strings; providing a bare date covers the full 24-hour UTC day.
- To see the specific podcasts where a sponsor is placing ads, use [particle/advertising-sponsor-shows](/apis/particle/advertising-sponsor-shows).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-sponsor.json`](../../../catalog/models/particle/advertising-sponsor.json) · Store page: https://www.sandbase.ai/model/particle/advertising-sponsor
