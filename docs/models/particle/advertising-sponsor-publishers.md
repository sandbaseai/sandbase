# Particle Advertising Sponsor Publishers API: pricing, parameters and code examples

`particle/advertising-sponsor-publishers` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.05 per call · **Modes:** sync

Use to tell network buys from per-show buys: a sponsor at 60 to 100 percent coverage of several publishers is buying bundles.

## Pricing

- **$0.05 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-sponsor-publishers", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-sponsor-publishers', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-sponsor-publishers", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-sponsor-publishers", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/advertising-sponsor-publishers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Sponsor id, or a company slug, domain, or id: a company reference aggregates across every sponsor linked to it.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |

## Details

This API returns the podcast publishers that a sponsor advertises across, ranked by the number of shows within each catalogue containing ad placements. It accepts a sponsor identifier, company slug, domain, or company ID to aggregate placements across linked profiles.

### Use cases

- Distinguishing whether a brand engages in network-level ad bundles or targets individual shows.
- Benchmarking which podcast publishers receive the highest ad volume from specific competitors.
- Mapping advertiser distribution to identify high-coverage brand relationships across publisher catalogues.
- Finding new prospective publisher networks based on common advertiser buying patterns.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-sponsor-publishers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Sponsor id, or a company slug, domain, or id: a company reference aggregates across every sponsor linked to it. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "256474e10a906fcefe87541dc265e4bb0094eeab3aac699a6819fb59fcef01bf",
      "capability": "advertising/sponsor/publishers",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "aFgEpKzh1Fu",
      "feedbackToken": "v1.WyIyNTY0NzRlMTBhOTA2ZmNlZmU4NzU0MWRjMjY1ZTRiYjAwOTRlZWFiM2FhYzY5OWE2ODE5ZmI1OWZjZWYwMWJmIiwicGFydGljbGUiLCJhZHZlcnRpc2luZy9zcG9uc29yL3B1Ymxpc2hlcnMiLDE3OT...",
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
      "providerRequestId": "d41509e6-f2cb-4fb8-9858-6b134247f543"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List containing the provider response metadata and result or error details for the execution. |
| `alexandria[].alexandriaId` | Unique hex-encoded execution identifier for the request. |
| `alexandria[].capability` | Name of the capability executed, such as advertising/sponsor/publishers. |
| `alexandria[].error.code` | String code describing the error condition, such as not_found. |
| `alexandria[].error.message` | Detailed message explaining why the request failed and how to resolve it. |
| `alexandria[].error.status` | HTTP status code integer representing the error result. |
| `alexandria[].provider` | Data provider responsible for servicing the capability. |

### Notes

- Sponsor and company identifiers can be discovered using [particle/companies-search](/apis/particle/companies-search) or [particle/advertising-sponsors](/apis/particle/advertising-sponsors).
- Passing a company domain, ID, or slug aggregates publisher ad data across all child sponsor entities associated with that company.
- Pagination is handled using the opaque `cursor` parameter from previous pages alongside an optional `limit` number.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-sponsor-publishers.json`](../../../catalog/models/particle/advertising-sponsor-publishers.json) · Store page: https://www.sandbase.ai/model/particle/advertising-sponsor-publishers
