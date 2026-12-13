# Particle Advertising Company Placements API: pricing, parameters and code examples

`particle/advertising-company-placements` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.05 per call · **Modes:** sync

Use for the feed of a company's actual ad reads, episode by episode, to read or audit them.

## Pricing

- **$0.05 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-company-placements", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-company-placements', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-company-placements", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-company-placements", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/advertising-company-placements` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Company slug (for example nvidia), domain (nvidia.com), or id.  |
| `limit` | number |  | Maximum records to return.  |
| `since` | string |  | Only episodes published on or after this ISO 8601 date or date-time.  |
| `until` | string |  | Only episodes published before this ISO 8601 date or date-time. A bare date covers that whole UTC day.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `podcast_id` | string |  | Only placements on one show.  |
| `sponsor_id` | string |  | Only placements attributed to this sponsor, keeping co-sponsors in the response.  |

## Details

The Particle Advertising Company Placements API returns a chronological feed of physical podcast ad reads attributed to a specified company, ordered newest first with episode, show, and sponsor context. It requires a company identifier, domain, or slug in the request body. Requests can optionally be filtered by specific sponsor, show, or publication date ranges.

### Use cases

- Audit individual podcast ad reads run by a specific company across different shows.
- Track newly published ad placements for a target brand within a given date window.
- Isolate ad placements where a company appeared alongside specific co-sponsors.
- Review historical ad read occurrences on a single podcast show.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-company-placements" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Company slug (for example nvidia), domain (nvidia.com), or id. |
| `sponsor_id` | string | No | Only placements attributed to this sponsor, keeping co-sponsors in the response. |
| `podcast_id` | string | No | Only placements on one show. |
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
      "alexandriaId": "d30e07d6abe0f828fbc2edd9aeda3910f24d59649b1ab38b4d68a90e8a0bb96a",
      "capability": "advertising/company/placements",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "aA8fhT2QoeZ",
      "feedbackToken": "v1.WyJkMzBlMDdkNmFiZTBmODI4ZmJjMmVkZDlhZWRhMzkxMGYyNGQ1OTY0OWIxYWIzOGI0ZDY4YTkwZThhMGJiOTZhIiwicGFydGljbGUiLCJhZHZlcnRpc2luZy9jb21wYW55L3BsYWNlbWVudHMiLDE3OT...",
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
      "providerRequestId": "81b0036c-ffe2-4a16-a03b-66f0b51d6e7c"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria` | An array containing execution results or status objects for the requested capability. |
| `alexandria[].alexandriaId` | The unique identifier string assigned to this specific execution result. |
| `alexandria[].capability` | The capability name executed, specifically 'advertising/company/placements'. |
| `alexandria[].error` | An error object present when the requested entity cannot be found or the request fails. |
| `alexandria[].error.code` | The standardized error code string, such as 'not_found'. |
| `alexandria[].error.message` | A human-readable explanation of why the request failed. |
| `alexandria[].error.status` | The HTTP status code associated with the error, such as 404. |
| `alexandria[].provider` | The source service that handled the query, which is 'particle'. |
| `alexandria[].providerRequestId` | The unique UUID assigned to the query by the underlying provider. |

### Notes

- Valid company identifiers, slugs, and domains can be discovered in advance using [particle/companies-search](/apis/particle/companies-search).
- Date parameters `since` and `until` accept ISO 8601 strings; providing a bare date for `until` covers the entirety of that UTC day.
- Pagination is handled using an opaque `cursor` string and a configurable `limit` (defaulting to 25), requiring identical filter parameters across subsequent requests.
- To review broader placement metrics or partner shows without episode-level granularity, refer to [particle/advertising-company-shows](/apis/particle/advertising-company-shows).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-company-placements.json`](../../../catalog/models/particle/advertising-company-placements.json) · Store page: https://www.sandbase.ai/model/particle/advertising-company-placements
