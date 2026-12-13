# BBB Profile API: pricing, parameters and code examples

`bbb/profile` · data API · BBB · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.002 per call · **Modes:** sync

One BBB business profile identified by its bbb.org profile URL or by bbb_id + business_id (from search): BBB letter grade with reasons, accreditation status and dates, file-opened/start/incorporation dates, years in…

## Pricing

- **$0.002 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bbb/profile"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bbb/profile', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("bbb/profile", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "bbb/profile", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/bbb/profile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | HTTPS www.bbb.org/{us\|ca}/<state>/<city>/profile/<category>/<name>-<bbb_id>-<business_id> profile URL (section suffixes such as /complaints are accepted). Provide either url, or bbb_id with business_id.  |
| `bbb_id` | string |  | 4-digit BBB office id from search results, e.g. 0825. Provide together with business_id.  |
| `country` | string |  | Accepted for compatibility; bbb.org resolves a profile from bbb_id and business_id alone.  |
| `business_id` | string |  | Numeric BBB business id from search results, e.g. 90019908. Provide together with bbb_id.  |

## Details

This API retrieves detailed Better Business Bureau (BBB) company profiles, including accreditation status, BBB letter grades, operational dates, contact information, and complaint and review summaries. Each lookup requires either a full bbb.org profile URL or a combination of a 4-digit BBB office ID and a numeric business ID. It is designed to verify company legitimacy and pull structured business reputation records.

### Use cases

- Verify merchant accreditation and BBB letter grades during supplier due diligence.
- Extract incorporation dates and years in business to assess counterparty risk.
- Monitor active consumer alerts and dispute volumes across vendor portfolios.
- Enrich business records with verified headquarters addresses, phone numbers, and official websites.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bbb/profile" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | No | HTTPS www.bbb.org/{us/ca}/<state>/<city>/profile/<category>/<name>-<bbb_id>-<business_id> profile URL (section suffixes such as /complaints are accepted). Provide either url, or bbb_id with business_id. |
| `bbb_id` | string | No | 4-digit BBB office id from search results, e.g. 0825. Provide together with business_id. |
| `business_id` | string | No | Numeric BBB business id from search results, e.g. 90019908. Provide together with bbb_id. |
| `country` | string | No | Accepted for compatibility; bbb.org resolves a profile from bbb_id and business_id alone. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "befc1e5bacfffa1b3157dc7b377d24839ed2c9b7fff1eaaa840ccfffee94da14",
      "capability": "businesses/profile",
      "error": {
        "code": "missing_option",
        "message": "businesses/profile requires one of url or bbb_id.",
        "status": 400
      },
      "feedbackRef": "aPD-DemcExF",
      "feedbackToken": "v1.WyJiZWZjMWU1YmFjZmZmYTFiMzE1N2RjN2IzNzdkMjQ4MzllZDJjOWI3ZmZmMWVhYWE4NDBjY2ZmZmVlOTRkYTE0IiwiYmJiLWJ1c2luZXNzLXByb2ZpbGVzLXJhdGluZ3MtY29tcGxhaW50IiwiYnVzaW...",
      "provider": "bbb-business-profiles-ratings-complaint"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique 64-character hexadecimal tracking hash for the request execution. |
| `alexandria[].capability` | Name of the service capability invoked for the request, such as businesses/profile. |
| `alexandria[].error.code` | Machine-readable error category string indicating the failure reason, such as missing_option. |
| `alexandria[].error.message` | Human-readable explanation of why the request could not be processed. |
| `alexandria[].error.status` | HTTP status code associated with the operation error. |
| `alexandria[].feedbackRef` | Short alphanumeric reference code used for debugging and operational tracking. |
| `alexandria[].provider` | Identifier of the internal data service handling the profile query. |

### Notes

- You must provide either a valid bbb.org profile URL in `url` or both `bbb_id` and `business_id` together; submitting an empty body returns a 400 error.
- Target business IDs and office IDs can be located using [bbb/search](/apis/bbb/search).
- To access individual customer feedback and dispute details, query [bbb/reviews](/apis/bbb/reviews) or [bbb/complaints](/apis/bbb/complaints).
- Data comes from BBB and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bbb/profile.json`](../../../catalog/models/bbb/profile.json) · Store page: https://www.sandbase.ai/model/bbb/profile
