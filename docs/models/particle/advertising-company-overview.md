# Particle Advertising Company Overview API: pricing, parameters and code examples

`particle/advertising-company-overview` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.05 per call · **Modes:** sync

Use for a company's podcast advertising footprint in one call, across all its brands.

## Pricing

- **$0.05 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-company-overview", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-company-overview', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-company-overview", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-company-overview", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/advertising-company-overview` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Company slug (for example nvidia), domain (nvidia.com), or id.  |
| `since` | string |  | Only episodes published on or after this ISO 8601 date or date-time.  |
| `until` | string |  | Only episodes published before this ISO 8601 date or date-time. A bare date covers that whole UTC day.  |

## Details

The Particle Advertising Company Overview API returns aggregated podcast advertising footprint data for a specific organization across all associated sponsor brands. It provides metrics such as totals, reach, read-type splits, and recent placements. Requests require a company identifier, slug, or domain, with optional ISO 8601 date filters.

### Use cases

- Analyze an organization's overall podcast advertising reach across its multiple subsidiary brands.
- Evaluate the distribution of host-read versus dynamic ad placements used by a competitor.
- Review recent podcast advertising placements funded by a specific corporate domain within a defined date range.
- Measure aggregate podcast sponsorship volume before querying individual show breakdowns.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-company-overview" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Company slug (for example nvidia), domain (nvidia.com), or id. |
| `since` | string | No | Only episodes published on or after this ISO 8601 date or date-time. |
| `until` | string | No | Only episodes published before this ISO 8601 date or date-time. A bare date covers that whole UTC day. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "41851906cdb537ddaf374a5886658b86a9fc979ea31724b4e8deca8f012239c7",
      "capability": "advertising/company/overview",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "aLDT2I73ZsQ",
      "feedbackToken": "v1.WyI0MTg1MTkwNmNkYjUzN2RkYWYzNzRhNTg4NjY1OGI4NmE5ZmM5NzllYTMxNzI0YjRlOGRlY2E4ZjAxMjIzOWM3IiwicGFydGljbGUiLCJhZHZlcnRpc2luZy9jb21wYW55L292ZXJ2aWV3IiwxNzk3MT...",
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
      "providerRequestId": "d1f23be8-8e17-45ff-8450-3085bf9bdd2c"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | A list of platform execution records and provider-level responses for the request. |
| `alexandria[].alexandriaId` | A unique hexadecimal identifier assigned to the specific query execution. |
| `alexandria[].capability` | The specific service capability executed, in this case 'advertising/company/overview'. |
| `alexandria[].error.code` | The machine-readable error string, such as 'not_found' when the company identifier is invalid. |
| `alexandria[].error.message` | A human-readable explanation of why the query failed, including guidance on obtaining valid identifiers. |
| `alexandria[].error.status` | The HTTP status code corresponding to the error condition, such as 404. |
| `alexandria[].feedbackToken` | A serialized tracking token associated with the query result for diagnostic feedback. |
| `alexandria[].provider` | The underlying data provider serving the response, indicated as 'particle'. |
| `alexandria[].providerRequestId` | The UUID assigned by the provider to track the incoming API request. |

### Notes

- The `id` parameter accepts a company slug (such as `nvidia`), a website domain (`nvidia.com`), or an internal ID; valid identifiers can be discovered using [particle/companies-search](/apis/particle/companies-search).
- Date boundaries `since` and `until` must be formatted as ISO 8601 dates or date-times; bare dates cover the entire UTC day.
- To retrieve a granular list of individual podcasts sponsored by the company, use [particle/advertising-company-shows](/apis/particle/advertising-company-shows).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-company-overview.json`](../../../catalog/models/particle/advertising-company-overview.json) · Store page: https://www.sandbase.ai/model/particle/advertising-company-overview
