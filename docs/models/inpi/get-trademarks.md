# INPI Get Trademarks API: pricing, parameters and code examples

`inpi/get-trademarks` · data API · INPI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

After search_trademarks, or when the office code + application number is known.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "inpi/get-trademarks", "ids": ["[]"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('inpi/get-trademarks', {'ids': ['[]']})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("inpi/get-trademarks", {
  "ids": [
    "[]"
  ]
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "inpi/get-trademarks", sandbase.Params{
	"ids": []any{"[]"},
})
```

Same call via the path form: `POST /v1/api/inpi/get-trademarks` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `ids` | array | yes | Trademark ids: office code (FR, EM, WO) followed by the application number.  |

## Details

The INPI Get Trademarks API retrieves comprehensive trademark records, including registration statuses, filing dates, Nice classifications, applicant information, and mark image URLs. It requires an array of up to 20 trademark identifiers, formatted as an office code followed by the application number. It is intended for batch lookups of known registrations or as a follow-up to trademark search queries.

### Use cases

- Retrieve current legal status and renewal dates for specific French, European, or WIPO trademarks.
- Extract registered Nice class numbers and associated goods and services text for trademark clearance checks.
- Fetch trademark applicant and legal representative details for portfolio auditing.
- Download mark image URLs to display registered logos in trademark management tools.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/inpi/get-trademarks" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"ids": ["[]"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `ids` | array<string> | Yes | Trademark ids: office code (FR, EM, WO) followed by the application number. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "77fcf7230ee31c770d866c2df6fe0e81465e16d974453682be1c505cdcf8b5d2",
      "capability": "intellectual-property-registers/get_trademarks",
      "error": {
        "code": "invalid_option",
        "message": "data-inpi-fr/get_trademarks: data/ids/0 must NOT have fewer than 3 characters.",
        "status": 400
      },
      "feedbackRef": "apvBg3MEXOD",
      "feedbackToken": "v1.WyI3N2ZjZjcyMzBlZTMxYzc3MGQ4NjZjMmRmNmZlMGU4MTQ2NWUxNmQ5NzQ0NTM2ODJiZTFjNTA1Y2RjZjhiNWQyIiwiZGF0YS1pbnBpLWZyIiwiaW50ZWxsZWN0dWFsLXByb3BlcnR5LXJlZ2lzdGVycy...",
      "provider": "data-inpi-fr"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List of response objects containing transaction metadata, registry results, or execution errors. |
| `alexandria[].alexandriaId` | Unique 64-character hexadecimal identifier assigned to the execution record. |
| `alexandria[].capability` | Name of the registry capability executed for the request. |
| `alexandria[].error.code` | Machine-readable error identifier indicating the reason for failure. |
| `alexandria[].error.message` | Human-readable explanation of the validation or processing error. |
| `alexandria[].error.status` | HTTP status code integer associated with the error condition. |
| `alexandria[].feedbackRef` | Short tracking reference string associated with the execution feedback entry. |
| `alexandria[].provider` | Identifier of the data provider source fulfilling the request. |

### Notes

- Each identifier string in `ids` must begin with a valid office code (FR, EM, or WO) followed by the application number and must be at least 3 characters long.
- A single request accepts a maximum of 20 trademark identifiers in the `ids` array.
- To look up trademark numbers by company name, mark text, or registration criteria, use [inpi/search-trademarks](/apis/inpi/search-trademarks).
- Data comes from INPI and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/inpi/get-trademarks.json`](../../../catalog/models/inpi/get-trademarks.json) · Store page: https://www.sandbase.ai/model/inpi/get-trademarks
