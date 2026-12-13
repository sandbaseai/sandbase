# USPTO Trademark Status API: pricing, parameters and code examples

`uspto/trademark-status` · data API · USPTO · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

You have a serial or registration number and need the current status and parties of the mark.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "uspto/trademark-status"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('uspto/trademark-status', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("uspto/trademark-status", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "uspto/trademark-status", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/uspto/trademark-status` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `serial_number` | string |  | 8-digit application serial number, e.g. 99363167. Exactly one of serial_number or registration_number. Pattern: ^[0-9]{8}$.  |
| `registration_number` | string |  | US registration number, e.g. 8203243. Pattern: ^[0-9]{6,8}$.  |

## Details

Trademark Status and Document Retrieval (tsdr.uspto.gov) record for one application serial number or registration number: mark text, status code and description, key dates, owners, goods and services by class, and prosecution history.

### When to use

You have a serial or registration number and need the current status and parties of the mark.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/uspto/trademark-status" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `registration_number` | string | No | US registration number, e.g. 8203243. Pattern: ^[0-9]{6,8}$. |
| `serial_number` | string | No | 8-digit application serial number, e.g. 99363167. Exactly one of serial_number or registration_number. Pattern: ^[0-9]{8}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "066d1abf1bfed8211125d018f27822cd637961d7093d12028d4ee8cf876b5a17",
      "capability": "intellectual-property/trademark_status",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: one of `serial_number` or `registration_number` is required",
        "status": 400
      },
      "feedbackRef": "aUwdzYDtfHy",
      "feedbackToken": "v1.WyIwNjZkMWFiZjFiZmVkODIxMTEyNWQwMThmMjc4MjJjZDYzNzk2MWQ3MDkzZDEyMDI4ZDRlZThjZjg3NmI1YTE3IiwidXNwdG8tZ292IiwiaW50ZWxsZWN0dWFsLXByb3BlcnR5L3RyYWRlbWFya19zdG...",
      "provider": "uspto-gov",
      "providerRequestId": "94319110-c833-40dc-8d24-8ff4c60796a8",
      "workflowRunId": "94319110-c833-40dc-8d24-8ff4c60796a8"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from USPTO through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/uspto/trademark-status.json`](../../../catalog/models/uspto/trademark-status.json) · Store page: https://www.sandbase.ai/model/uspto/trademark-status
