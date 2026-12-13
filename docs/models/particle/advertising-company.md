# Particle Advertising Company API: pricing, parameters and code examples

`particle/advertising-company` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Use for the company record behind a sponsor, an entity or a companies/search hit.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-company", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-company', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-company", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-company", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/advertising-company` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Company slug (for example nvidia), domain (nvidia.com), or id.  |

## Details

The Particle Advertising Company API returns baseline company records including names, descriptions, profile links, and cross-reference identifiers like CIK, ticker, domain, and QID. It requires a single identifier such as a company slug, domain name, or internal ID. For advertising metrics and placement history for a company, see the related endpoint.

### Use cases

- Resolve a sponsor identifier retrieved from an ad read to its primary company profile.
- Map a company domain or ticker to Particle internal identifiers and metadata.
- Retrieve official profile and web links associated with a podcast advertiser.
- Verify entity details discovered through company search results.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-company" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Company slug (for example nvidia), domain (nvidia.com), or id. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "8f2423c40b5970978de82f1353e955d54bd2a484d55afe0c9d6c4b8447572644",
      "capability": "advertising/company",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "abHSBu6U1Jk",
      "feedbackToken": "v1.WyI4ZjI0MjNjNDBiNTk3MDk3OGRlODJmMTM1M2U5NTVkNTRiZDJhNDg0ZDU1YWZlMGM5ZDZjNGI4NDQ3NTcyNjQ0IiwicGFydGljbGUiLCJhZHZlcnRpc2luZy9jb21wYW55IiwxNzk3MTgwOTI4XQ.J35...",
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
      "providerRequestId": "2829673b-07b9-480d-9a34-ee055c53cb92"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | Array containing provider execution results and metadata blocks. |
| `alexandria[].alexandriaId` | Unique 64-character hex hash identifying this execution record. |
| `alexandria[].capability` | Name of the capability executed, such as 'advertising/company'. |
| `alexandria[].error.code` | Machine-readable error code string returned when a record cannot be located. |
| `alexandria[].error.message` | Human-readable explanation of why the company lookup failed. |
| `alexandria[].error.status` | HTTP status code representing the error state, such as 404. |
| `alexandria[].provider` | Identifier string of the downstream data provider. |
| `alexandria[].providerRequestId` | UUID tracking the specific query at the provider level. |

### Notes

- Accepts a company slug (such as 'nvidia'), a domain (such as 'nvidia.com'), or an internal ID via the 'id' parameter.
- Valid identifiers and slugs can be discovered using [particle/companies-search](/apis/particle/companies-search).
- To analyze a company's podcast ad placements and commercial footprint instead of base metadata, use [particle/advertising-company-overview](/apis/particle/advertising-company-overview).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-company.json`](../../../catalog/models/particle/advertising-company.json) · Store page: https://www.sandbase.ai/model/particle/advertising-company
