# Particle Companies People API: pricing, parameters and code examples

`particle/companies-people` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.05 per call · **Modes:** sync

Use to find executives and role holders at a company, or the marketing, brand and partnerships contacts a sponsorship conversation would go to.

## Pricing

- **$0.05 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/companies-people", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/companies-people', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/companies-people", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/companies-people", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/companies-people` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Company slug (for example nvidia), domain (nvidia.com), or id.  |
| `role` | string |  | Only people in this contact role class, the ones a sponsorship pitch would reach.  |
| `limit` | number |  | Maximum records to return.  |
| `title` | string |  | Case-insensitive substring of the role title, for example chief or founder.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `current_only` | string |  | Only people currently in a role there. Set false to include past roles.  |

## Details

The Particle Companies People API returns records for people associated with a company, sorted with current positions and most recently joined roles first. It requires a company identifier such as an ID, domain name, or slug. Requests can also filter by current employment status, job title substrings, or specific sponsorship and marketing roles.

### Use cases

- Identify current executive leadership and founders at a target company.
- Find brand, marketing, and partnership decision-makers for podcast sponsorship outreach.
- Track former executives and employee departures by including past roles.
- Locate specific role holders across an organization using title substring searches.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/companies-people" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Company slug (for example nvidia), domain (nvidia.com), or id. |
| `current_only` | string | No | Only people currently in a role there. Set false to include past roles. |
| `title` | string | No | Case-insensitive substring of the role title, for example chief or founder. |
| `role` | string | No | Only people in this contact role class, the ones a sponsorship pitch would reach. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "f671bcb3638adc3f6b9c939e0f9322ffaaa46363035d893a992d59e9f77d6eef",
      "capability": "companies/people",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "aw_TOBhPFK5",
      "feedbackToken": "v1.WyJmNjcxYmNiMzYzOGFkYzNmNmI5YzkzOWUwZjkzMjJmZmFhYTQ2MzYzMDM1ZDg5M2E5OTJkNTllOWY3N2Q2ZWVmIiwicGFydGljbGUiLCJjb21wYW5pZXMvcGVvcGxlIiwxNzk3MTgwOTI2XQ.NNz7cce...",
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
      "providerRequestId": "7f4e4b33-83bc-4be0-a4e9-b5bfda92bb75"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria` | An array containing execution metadata, capability status, and provider responses. |
| `alexandria[].capability` | The specific endpoint capability invoked, such as 'companies/people'. |
| `alexandria[].error.code` | A machine-readable error classification string, such as 'not_found'. |
| `alexandria[].error.message` | A human-readable explanation of why the company lookup failed. |
| `alexandria[].error.status` | The HTTP status code representing the outcome of the request, such as 404. |
| `alexandria[].provider` | The name of the upstream service handling the query, such as 'particle'. |
| `alexandria[].providerRequestId` | A UUID assigned by the upstream provider to track the individual transaction. |

### Notes

- The required 'id' parameter accepts a company slug (e.g., 'nvidia'), domain (e.g., 'nvidia.com'), or internal ID; if unknown, retrieve them via [particle/companies-search](/apis/particle/companies-search).
- Pagination is handled via an opaque 'cursor' string; repeat all original filter parameters alongside the cursor when fetching subsequent pages.
- Results can be restricted to active personnel using 'current_only', or narrowed by role classification (such as 'marketing') and case-insensitive 'title' substrings.
- Detailed individual backgrounds can be further inspected using [particle/people-profile](/apis/particle/people-profile).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/companies-people.json`](../../../catalog/models/particle/companies-people.json) · Store page: https://www.sandbase.ai/model/particle/companies-people
