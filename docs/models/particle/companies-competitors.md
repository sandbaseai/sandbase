# Particle Companies Competitors API: pricing, parameters and code examples

`particle/companies-competitors` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.05 per call · **Modes:** sync

Use for a company's competitive set with the reason each one is on it, before comparing their podcast presence or advertising.

## Pricing

- **$0.05 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/companies-competitors", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/companies-competitors', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/companies-competitors", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/companies-competitors", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/companies-competitors` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Company slug (for example nvidia), domain (nvidia.com), or id.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |

## Details

This API returns a company's competitors ordered by prominence metrics like news coverage, market capitalization, and podcast mentions, including the specific basis for each competitive relationship. It requires a company identifier such as a slug, domain name, or ID, and accepts optional parameters for result limits and pagination cursors.

### Use cases

- Compile a list of primary competitors to benchmark podcast advertising campaigns against peer organizations.
- Identify direct market rivals using a corporate website domain to evaluate competitive media presence.
- Determine the contextual basis for competitive relationships across companies within the same sector.
- Seed competitive intelligence dashboards with prioritized competitor entities for ongoing monitoring.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/companies-competitors" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Company slug (for example nvidia), domain (nvidia.com), or id. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "012c572adfb1e48cd309643d7941fd806785775c1f8a0949f373706983e2f607",
      "capability": "companies/competitors",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "auc0kPXXXme",
      "feedbackToken": "v1.WyIwMTJjNTcyYWRmYjFlNDhjZDMwOTY0M2Q3OTQxZmQ4MDY3ODU3NzVjMWY4YTA5NDlmMzczNzA2OTgzZTJmNjA3IiwicGFydGljbGUiLCJjb21wYW5pZXMvY29tcGV0aXRvcnMiLDE3OTcxODA5Mjdd.x...",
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
      "providerRequestId": "407bb62e-52ca-4dd0-af39-477c1f5e81b5"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List containing execution metadata, provider identifiers, and returned data or error payloads. |
| `alexandria[].alexandriaId` | Unique 64-character hexadecimal identifier assigned to the query execution. |
| `alexandria[].capability` | The specific capability endpoint evaluated, such as companies/competitors. |
| `alexandria[].error.code` | Machine-readable error category string, such as not_found. |
| `alexandria[].error.message` | Human-readable description explaining the reason for the error and potential corrective actions. |
| `alexandria[].error.status` | Standard numeric HTTP status code associated with the operation result, such as 404. |
| `alexandria[].provider` | Identifier of the data provider that processed the capability request. |
| `alexandria[].providerRequestId` | UUID string identifying the transaction within the service provider's system. |

### Notes

- The id field accepts a company slug (such as nvidia), domain (such as nvidia.com), or internal identifier; valid IDs can be discovered using [particle/companies-search](/apis/particle/companies-search).
- Pagination is handled using limit to restrict record count and cursor to fetch subsequent pages without altering other request parameters.
- Competitor lists can be paired with [particle/advertising-company-overview](/apis/particle/advertising-company-overview) to evaluate comparative ad placements across identified peers.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/companies-competitors.json`](../../../catalog/models/particle/companies-competitors.json) · Store page: https://www.sandbase.ai/model/particle/companies-competitors
