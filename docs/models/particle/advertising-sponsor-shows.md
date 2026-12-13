# Particle Advertising Sponsor Shows API: pricing, parameters and code examples

`particle/advertising-sponsor-shows` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.05 per call · **Modes:** sync

Use for where an advertiser buys: the canonical footprint of one sponsor, or of a whole company across its brands.

## Pricing

- **$0.05 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-sponsor-shows", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-sponsor-shows', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-sponsor-shows", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-sponsor-shows", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/advertising-sponsor-shows` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Sponsor id, or a company slug, domain, or id: a company reference aggregates across every sponsor linked to it.  |
| `limit` | number |  | Maximum records to return.  |
| `since` | string |  | Only episodes published on or after this ISO 8601 date or date-time.  |
| `until` | string |  | Only episodes published before this ISO 8601 date or date-time. A bare date covers that whole UTC day.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |

## Details

The Particle Advertising Sponsor Shows API returns podcast shows that run ad placements for a specified sponsor or parent company, ordered by the number of sponsoring episodes. It requires an identifier corresponding to a sponsor ID, company slug, domain, or company ID. Optional parameters allow filtering by publication dates and paginating through results.

### Use cases

- Identify every podcast show where a specific sponsor brand buys ad placements.
- Map the full podcast advertising footprint across all child brands of a parent company.
- Analyze which podcast shows carry the highest volume of ad inventory for a competitor.
- Track historical ad buys for a company within a specific date range.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-sponsor-shows" \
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
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "2bc51f7082688b29575cd1cb355508c7169786ec56ef49fc389afbee319b13ab",
      "capability": "advertising/sponsor/shows",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "a9PtdOLFZGU",
      "feedbackToken": "v1.WyIyYmM1MWY3MDgyNjg4YjI5NTc1Y2QxY2IzNTU1MDhjNzE2OTc4NmVjNTZlZjQ5ZmMzODlhZmJlZTMxOWIxM2FiIiwicGFydGljbGUiLCJhZHZlcnRpc2luZy9zcG9uc29yL3Nob3dzIiwxNzk3MTgwOT...",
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
      "providerRequestId": "f0babaab-09f8-4755-8c8f-0da624517938"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List containing response metadata, execution details, or error results for the requested entity. |
| `alexandria[].alexandriaId` | Unique 64-character hexadecimal identifier representing this specific execution response. |
| `alexandria[].capability` | The capability string denoting the endpoint invoked, in this case 'advertising/sponsor/shows'. |
| `alexandria[].error.code` | Machine-readable status string returned when a lookup fails, such as 'not_found'. |
| `alexandria[].error.message` | Human-readable explanation of why the request failed and how to locate a valid identifier. |
| `alexandria[].error.status` | Standard HTTP error code associated with the failed request, such as 404. |
| `alexandria[].provider` | Service handling the query, identified as 'particle'. |

### Notes

- Valid sponsor and company identifiers can be retrieved using [particle/companies-search](/apis/particle/companies-search) or [particle/advertising-sponsors](/apis/particle/advertising-sponsors).
- Company references automatically aggregate advertising data across all associated child brands and sponsors.
- The 'since' and 'until' filter parameters require ISO 8601 date or date-time strings.
- Pagination is handled via an opaque 'cursor' string; repeat the original query filters alongside the cursor when fetching subsequent pages.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-sponsor-shows.json`](../../../catalog/models/particle/advertising-sponsor-shows.json) · Store page: https://www.sandbase.ai/model/particle/advertising-sponsor-shows
