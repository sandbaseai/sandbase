# Namecheap Check Domains API: pricing, parameters and code examples

`namecheap/check-domains` · data API · Namecheap · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

You already know the exact names to check.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "namecheap/check-domains", "domains": ["[]"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('namecheap/check-domains', {'domains': ['[]']})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("namecheap/check-domains", {
  "domains": [
    "[]"
  ]
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "namecheap/check-domains", sandbase.Params{
	"domains": []any{"[]"},
})
```

Same call via the path form: `POST /v1/api/namecheap/check-domains` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `domains` | array | yes | Exact domain names, ASCII, e.g. "coffee.shop". Duplicates are removed; names are lowercased.  |
| `include_pricing` | boolean |  | Also attach Namecheap's displayed standard register/renew/transfer pricing per TLD (one extra request).  |
| `include_aftermarket` | boolean |  | Also query the Namecheap aftermarket listing status for each name (one extra request).  |

## Details

The Namecheap Check Domains API checks registration availability for up to 28 specific domain names. It takes an array of exact domain names along with optional flags to fetch aftermarket listings and standard TLD pricing. The response provides availability states, premium rates, registrar hints, and pricing data.

### Use cases

- Verify the availability of a specific batch of domain names before purchase.
- Check if targeted domains are listed on Namecheap's aftermarket.
- Retrieve current USD quotes and premium renewal fees for selected domains.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/namecheap/check-domains" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"domains": ["[]"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `domains` | array<string> | Yes | Exact domain names, ASCII, e.g. "coffee.shop". Duplicates are removed; names are lowercased. |
| `include_aftermarket` | boolean | No | Also query the Namecheap aftermarket listing status for each name (one extra request). |
| `include_pricing` | boolean | No | Also attach Namecheap's displayed standard register/renew/transfer pricing per TLD (one extra request). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "8453c8837452bad17b8ebc1efa34e0ffc53260a10ee95350728acca09b6ca8e0",
      "capability": "domains/check_domains",
      "error": {
        "code": "invalid_option",
        "message": "namecheap-com/check_domains: data/domains/0 must NOT have fewer than 3 characters, data/domains/0 must match pattern \"^[A-Za-z0-9](?:[A-Za-z0-9-]{0,62})(?:\\....",
        "status": 400
      },
      "feedbackRef": "a1N0SZgA8Ld",
      "feedbackToken": "v1.WyI4NDUzYzg4Mzc0NTJiYWQxN2I4ZWJjMWVmYTM0ZTBmZmM1MzI2MGExMGVlOTUzNTA3MjhhY2NhMDliNmNhOGUwIiwibmFtZWNoZWFwLWNvbSIsImRvbWFpbnMvY2hlY2tfZG9tYWlucyIsMTc5NzE2Nz...",
      "provider": "namecheap-com"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List of responses or execution records for the requested operation. |
| `alexandria[].alexandriaId` | Unique internal identifier for the execution record. |
| `alexandria[].capability` | The specific API capability or endpoint that was executed. |
| `alexandria[].error` | Error object containing failure details if the request failed validation or execution. |
| `alexandria[].error.code` | Machine-readable error classification string, such as invalid_option. |
| `alexandria[].error.message` | Human-readable description of why the request failed validation rules. |
| `alexandria[].error.status` | HTTP status code associated with the error condition. |
| `alexandria[].feedbackToken` | Encrypted or encoded token associated with this execution for debugging and feedback tracking. |
| `alexandria[].provider` | The service provider executing the query, such as namecheap-com. |

### Notes

- Domain names must be provided as valid ASCII strings with at least 3 characters in the sld.tld format.
- Input domains are automatically lowercased and deduplicated, accepting up to 28 domain names per call.
- To generate names using a base keyword and multiple extensions instead of explicit names, use [namecheap/search-domains](/apis/namecheap/search-domains).
- Data comes from Namecheap and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/namecheap/check-domains.json`](../../../catalog/models/namecheap/check-domains.json) · Store page: https://www.sandbase.ai/model/namecheap/check-domains
