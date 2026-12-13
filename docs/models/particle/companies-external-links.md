# Particle Companies External Links API: pricing, parameters and code examples

`particle/companies-external-links` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.03 per call · **Modes:** sync

Use to get a company's handles, domain, CIK or ticker.

## Pricing

- **$0.03 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/companies-external-links", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/companies-external-links', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/companies-external-links", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/companies-external-links", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/companies-external-links` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Company slug (for example nvidia), domain (nvidia.com), or id.  |
| `limit` | number |  | Maximum records to return. Omit for all of them.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |

## Details

This API retrieves external links and cross-reference identifiers for a company, including web domains, social media handles, Wikidata QIDs, SEC CIK numbers, and stock tickers. Requests require a company identifier, slug, or domain. You can paginate through results using cursor tokens or retrieve all identifiers by omitting the limit.

### Use cases

- Look up official stock tickers and SEC CIK numbers using a company's web domain.
- Enrich company profiles with official LinkedIn and social media account URLs.
- Map corporate database records to Wikidata QID identifiers for knowledge graph linking.
- Resolve company slugs retrieved from search results to their associated web properties.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/companies-external-links" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Company slug (for example nvidia), domain (nvidia.com), or id. |
| `limit` | number | No | Maximum records to return. Omit for all of them. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "1e2cd421b299cf58ec0f704157b726bb49033405c6249f3ee687a96f8938d7a1",
      "capability": "companies/external-links",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "aVxdK_VDgN-",
      "feedbackToken": "v1.WyIxZTJjZDQyMWIyOTljZjU4ZWMwZjcwNDE1N2I3MjZiYjQ5MDMzNDA1YzYyNDlmM2VlNjg3YTk2Zjg5MzhkN2ExIiwicGFydGljbGUiLCJjb21wYW5pZXMvZXh0ZXJuYWwtbGlua3MiLDE3OTcxODA5Mj...",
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
      "providerRequestId": "2187878a-4a27-4e2d-870d-73be2a5c8668"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique internal identifier for the execution record. |
| `alexandria[].capability` | The specific capability invoked for the request, such as companies/external-links. |
| `alexandria[].provider` | The data provider that handled the request. |
| `alexandria[].providerRequestId` | Unique request identifier assigned by the provider for tracking. |
| `alexandria[].error.code` | Machine-readable error string returned if the company ID was not found. |
| `alexandria[].error.message` | Detailed message explaining the failure and remediation steps. |
| `alexandria[].error.status` | HTTP status code associated with the error condition. |

### Notes

- The id parameter accepts a company slug, domain, or ID; slugs and IDs can be located using [particle/companies-search](/apis/particle/companies-search).
- Omitting the limit parameter returns all known external links and identifiers for the company.
- To perform the reverse mapping from an external identifier or URL back to a company, use [particle/entities-lookup](/apis/particle/entities-lookup).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/companies-external-links.json`](../../../catalog/models/particle/companies-external-links.json) · Store page: https://www.sandbase.ai/model/particle/companies-external-links
