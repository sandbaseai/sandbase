# Particle Advertising Company Prospects API: pricing, parameters and code examples

`particle/advertising-company-prospects` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.05 per call · **Modes:** sync

Use as a buy-side prospect list: where an advertiser could go next, with the shows it already buys as the reason.

## Pricing

- **$0.05 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-company-prospects", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-company-prospects', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-company-prospects", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-company-prospects", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/advertising-company-prospects` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Company slug (for example nvidia), domain (nvidia.com), or id.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `include` | string |  | Pass via to attach, per recommendation, the company's own shows that led to it.  |
| `language` | string |  | Only shows in this ISO 639-1 language.  |
| `min_score` | number |  | Only recommendations at or above this score, within the 200 strongest.  |

## Details

The Particle Advertising Company Prospects API returns recommended podcast shows that a company does not currently advertise on, ranked by their similarity to shows the company already sponsors. It requires an identifier for the company—such as a slug, domain, or ID—and allows filtering by similarity score, language, and page limits. When the target company has no active podcast advertising presence, the result set is empty.

### Use cases

- Generate a buy-side media prospect list showing which podcasts an advertiser should target next based on existing placements.
- Inspect the rationale connecting new podcast recommendations to an advertiser's historical sponsorships using the inclusion parameter.
- Filter ad expansion targets to specific broadcast languages to align with regional media budgets.
- Prioritize candidate podcast shows by setting a minimum similarity threshold within top-performing prospect tiers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-company-prospects" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Company slug (for example nvidia), domain (nvidia.com), or id. |
| `include` | string | No | Pass via to attach, per recommendation, the company's own shows that led to it. |
| `min_score` | number | No | Only recommendations at or above this score, within the 200 strongest. |
| `language` | string | No | Only shows in this ISO 639-1 language. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "6ba0bc6d3d495fc4565db74d63efc08a07b7f28e284750f6d9fd7e0a62738214",
      "capability": "advertising/company/prospects",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "aZDVoT9N8SL",
      "feedbackToken": "v1.WyI2YmEwYmM2ZDNkNDk1ZmM0NTY1ZGI3NGQ2M2VmYzA4YTA3YjdmMjhlMjg0NzUwZjZkOWZkN2UwYTYyNzM4MjE0IiwicGFydGljbGUiLCJhZHZlcnRpc2luZy9jb21wYW55L3Byb3NwZWN0cyIsMTc5Nz...",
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
      "providerRequestId": "026d32db-eff1-4522-a274-fa25e81ceffc"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | The list of response payloads and execution metadata returned by the service. |
| `alexandria[].alexandriaId` | The unique hex-encoded tracking identifier for this execution record. |
| `alexandria[].capability` | The specific API capability invoked, represented as a string path. |
| `alexandria[].error` | An error object containing failure details if the lookup did not find the specified company. |
| `alexandria[].error.code` | The machine-readable error classification string, such as not_found. |
| `alexandria[].error.message` | A human-readable explanation of the error and guidance for resolving missing identifier lookups. |
| `alexandria[].error.status` | The HTTP status code associated with the internal operation, such as 404. |
| `alexandria[].provider` | The upstream data engine providing the company advertising analysis. |
| `alexandria[].providerRequestId` | A UUID string assigned by the underlying data provider for request tracking. |

### Notes

- To resolve an invalid identifier or not_found error, query [particle/companies-search](/apis/particle/companies-search) first to obtain verified slugs and entity IDs.
- Pass `include="via"` in the request to attach the advertiser's existing shows that generated each prospect recommendation.
- The API returns an empty list if the requested company has no recorded podcast advertising activity.
- Pagination is handled using the opaque `cursor` parameter; the same filter settings must be supplied alongside the cursor when fetching subsequent pages.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-company-prospects.json`](../../../catalog/models/particle/advertising-company-prospects.json) · Store page: https://www.sandbase.ai/model/particle/advertising-company-prospects
