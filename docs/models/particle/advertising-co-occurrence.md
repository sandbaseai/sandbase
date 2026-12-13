# Particle Advertising Co Occurrence API: pricing, parameters and code examples

`particle/advertising-co-occurrence` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.05 per call · **Modes:** sync

Use for who a sponsor shares ad breaks with: the advertisers that buy the same inventory.

## Pricing

- **$0.05 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-co-occurrence"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-co-occurrence', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-co-occurrence", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-co-occurrence", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/particle/advertising-co-occurrence` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `company_id` | string |  | Only pairs involving this company, by id, domain or entity slug.  |
| `sponsor_id` | string |  | Only pairs involving this sponsor.  |

## Details

The Particle Advertising Co Occurrence API returns pairs of sponsors and advertisers that frequently appear together across the same podcast episodes. It filters co-occurrence relationships based on an advertiser identifier or company identifier. When no filters are provided, the query can time out across the broader dataset.

### Use cases

- Identify which competing or complementary brands share ad breaks with a target sponsor.
- Discover alternative advertisers that buy the same podcast inventory as a specific company.
- Analyze media planning overlap between brands across episode-level ad placements.
- Target prospect advertisers based on existing co-occurrence patterns with current show sponsors.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-co-occurrence" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `sponsor_id` | string | No | Only pairs involving this sponsor. |
| `company_id` | string | No | Only pairs involving this company, by id, domain or entity slug. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "85b05369cd0fb90b737daba5f050ccb41df6cb2e1caf4308ad1983d87c5ed384",
      "capability": "advertising/co-occurrence",
      "error": {
        "code": "deadline_exceeded",
        "message": "The request took too long. Please try again.",
        "status": 504
      },
      "feedbackRef": "aqFzXD-dn8z",
      "feedbackToken": "v1.WyI4NWIwNTM2OWNkMGZiOTBiNzM3ZGFiYTVmMDUwY2NiNDFkZjZjYjJlMWNhZjQzMDhhZDE5ODNkODdjNWVkMzg0IiwicGFydGljbGUiLCJhZHZlcnRpc2luZy9jby1vY2N1cnJlbmNlIiwxNzk3MTgxMD...",
      "provider": "particle",
      "providerRequestId": "a0740c74-1576-486f-8baf-90afd72a6ee9"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List of response objects containing data or status reports for the co-occurrence query. |
| `alexandria[].alexandriaId` | Hexadecimal unique identifier assigned to the query execution. |
| `alexandria[].capability` | The specific service capability executed, which is advertising/co-occurrence. |
| `alexandria[].error.code` | Machine-readable error string indicating why the request did not complete, such as deadline_exceeded. |
| `alexandria[].error.message` | Human-readable description of the error encountered during execution. |
| `alexandria[].error.status` | HTTP status code associated with the internal error state, such as 504. |
| `alexandria[].feedbackRef` | Short tracking reference string for debugging and support requests. |
| `alexandria[].feedbackToken` | Opaque encoded token associated with request telemetry and feedback. |
| `alexandria[].provider` | Identifier of the upstream data engine providing the co-occurrence analysis. |
| `alexandria[].providerRequestId` | UUID assigned to the provider request. |

### Notes

- Use `sponsor_id` or `company_id` to constrain searches to specific entities, as open-ended requests can trigger a 504 `deadline_exceeded` error.
- Pagination is handled via an opaque `cursor` string and a numeric `limit` parameter, with previous filters required alongside the cursor on subsequent pages.
- To look up detailed sponsor profiles before querying co-occurrence, use [particle/advertising-sponsor](/apis/particle/advertising-sponsor) or find company placements with [particle/advertising-company-placements](/apis/particle/advertising-company-placements).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-co-occurrence.json`](../../../catalog/models/particle/advertising-co-occurrence.json) · Store page: https://www.sandbase.ai/model/particle/advertising-co-occurrence
