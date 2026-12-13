# Particle Advertising Company Shows API: pricing, parameters and code examples

`particle/advertising-company-shows` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.05 per call · **Modes:** sync

Use for where a company advertises, ranked by volume, with the reads to sample.

## Pricing

- **$0.05 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-company-shows", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-company-shows', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-company-shows", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-company-shows", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/advertising-company-shows` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Company slug (for example nvidia), domain (nvidia.com), or id.  |
| `limit` | number |  | Rows per page. This endpoint caps at 24.  |
| `since` | string |  | Only episodes published on or after this ISO 8601 date or date-time.  |
| `until` | string |  | Only episodes published before this ISO 8601 date or date-time. A bare date covers that whole UTC day.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `podcast_id` | string |  | Only one show.  |
| `sponsor_id` | string |  | Narrow rows to this sponsor identity while keeping the company constraint.  |
| `publisher_id` | string |  | Only one publisher's shows.  |
| `preview_limit` | number |  | Previews per show when previews are included.  |
| `include_facets` | boolean |  | Include exhaustive show and network filter metadata; honoured only without a cursor.  |
| `include_previews` | string |  | Include recent ad segment previews per show.  |
| `include_sponsors` | string |  | Include company-wide sponsor totals.  |

## Details

The Particle Advertising Company Shows API returns a list of podcast shows ranked by an organization's advertisement count on them, including sponsor breakdowns and sample ad reads. It requires a company identifier such as a slug, domain name, or entity ID. Optional parameters filter by specific sponsor, publisher, show, or publication date range.

### Use cases

- Identify which podcast shows receive the highest ad placement volume from a target company.
- Sample recent ad read previews across a company's sponsored podcast network.
- Analyze an organization's advertising presence across specific podcast publishers or networks.
- Track historical podcast show sponsorship patterns for a brand using publication date bounds.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-company-shows" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Company slug (for example nvidia), domain (nvidia.com), or id. |
| `sponsor_id` | string | No | Narrow rows to this sponsor identity while keeping the company constraint. |
| `podcast_id` | string | No | Only one show. |
| `publisher_id` | string | No | Only one publisher's shows. |
| `include_facets` | boolean | No | Include exhaustive show and network filter metadata; honoured only without a cursor. |
| `include_sponsors` | string | No | Include company-wide sponsor totals. |
| `include_previews` | string | No | Include recent ad segment previews per show. |
| `preview_limit` | number | No | Previews per show when previews are included. |
| `since` | string | No | Only episodes published on or after this ISO 8601 date or date-time. |
| `until` | string | No | Only episodes published before this ISO 8601 date or date-time. A bare date covers that whole UTC day. |
| `limit` | number | No | Rows per page. This endpoint caps at 24. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "830e75cf11d05243894f52e001830a903ce640eaa723ca3a76f16d68bead2ce1",
      "capability": "advertising/company/shows",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "aWEFaNDY2BA",
      "feedbackToken": "v1.WyI4MzBlNzVjZjExZDA1MjQzODk0ZjUyZTAwMTgzMGE5MDNjZTY0MGVhYTcyM2NhM2E3NmYxNmQ2OGJlYWQyY2UxIiwicGFydGljbGUiLCJhZHZlcnRpc2luZy9jb21wYW55L3Nob3dzIiwxNzk3MTgwOT...",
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
      "providerRequestId": "0144335a-3429-4795-bd39-2cf46b63c169"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | Array containing provider execution results, status messages, and payload data. |
| `alexandria[].alexandriaId` | Unique 64-character hexadecimal identifier for the request record. |
| `alexandria[].capability` | The capability string of the queried endpoint, here 'advertising/company/shows'. |
| `alexandria[].error.code` | Error code identifier string indicating the failure reason, such as 'not_found'. |
| `alexandria[].error.message` | Text explanation describing why the request could not be fulfilled. |
| `alexandria[].error.status` | Standard HTTP numeric status code associated with the error response. |
| `alexandria[].provider` | The name of the upstream data provider handling the request. |
| `alexandria[].providerRequestId` | UUID assigned to the operation by the provider for tracking and diagnostics. |

### Notes

- Identify companies using their slug (e.g., 'nvidia'), domain ('nvidia.com'), or specific ID retrieved from [particle/companies-search](/apis/particle/companies-search).
- Results are paginated up to a hard cap of 24 rows per page using an opaque 'cursor' string; cursor requests cannot use the 'include_facets' parameter.
- Filter episodes by publishing timeline using ISO 8601 timestamps or dates in the 'since' and 'until' query parameters.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-company-shows.json`](../../../catalog/models/particle/advertising-company-shows.json) · Store page: https://www.sandbase.ai/model/particle/advertising-company-shows
