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

Full trademark records for up to 20 site identifiers (FR5275249, EM019408702, WO1936936) from the JSON detail-by-id endpoint: status, dates, Nice classes with goods and services text, applicants, current holders (FR), representatives and the mark image URL.

### When to use

After search_trademarks, or when the office code + application number is known.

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

### Notes

- Data comes from INPI through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/inpi/get-trademarks.json`](../../../catalog/models/inpi/get-trademarks.json) · Store page: https://www.sandbase.ai/model/inpi/get-trademarks
