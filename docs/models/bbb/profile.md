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

One BBB business profile identified by its bbb.org profile URL or by bbb_id + business_id (from search): BBB letter grade with reasons, accreditation status and dates, file-opened/start/incorporation dates, years in business, entity type, categories, address, coordinates, contacts, websites, social links, local BBB office, alerts, and complaint and customer-review totals.

### When to use

One BBB business profile identified by its bbb.org profile URL or by bbb_id + business_id (from search): BBB letter grade with reasons, accreditation status and dates, file-opened/start/incorporation dates, years in business, entity type, categories, address, coordinates, contacts, websites, social links, local BBB office, alerts, and complaint and customer-review totals.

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

### Notes

- Data comes from BBB through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bbb/profile.json`](../../../catalog/models/bbb/profile.json) · Store page: https://www.sandbase.ai/model/bbb/profile
