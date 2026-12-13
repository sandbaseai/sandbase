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

This API retrieves USPTO Trademark Status and Document Retrieval (TSDR) data for a single trademark, including mark text, prosecution history, ownership details, and goods and services classifications. Requests require either an 8-digit application serial number or a 6- to 8-digit registration number. Exactly one of these two identification parameters must be supplied.

### Use cases

- Checking the current filing status and renewal deadlines for a registered trademark number.
- Tracking office actions and prosecution events on a pending trademark application.
- Verifying registered owner entity names and correspondence addresses for legal due diligence.
- Inspecting goods and services descriptions across international classes for an active mark.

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
      "alexandriaId": "117ee6f39078e0d66277c86e02a5b559b3e7eac782dd9a0ddf1750ee912c3fee",
      "capability": "intellectual-property/trademark_status",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: one of `serial_number` or `registration_number` is required",
        "status": 400
      },
      "feedbackRef": "aiK4B_f8CfW",
      "feedbackToken": "v1.WyIxMTdlZTZmMzkwNzhlMGQ2NjI3N2M4NmUwMmE1YjU1OWIzZTdlYWM3ODJkZDlhMGRkZjE3NTBlZTkxMmMzZmVlIiwidXNwdG8tZ292IiwiaW50ZWxsZWN0dWFsLXByb3BlcnR5L3RyYWRlbWFya19zdG...",
      "provider": "uspto-gov",
      "providerRequestId": "a20c77ba-6819-4ef6-a34c-8a584be7f6f0",
      "workflowRunId": "a20c77ba-6819-4ef6-a34c-8a584be7f6f0"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List containing execution outputs and processing metadata for the submitted trademark query. |
| `alexandria[].alexandriaId` | Unique hex-encoded string identifier for the execution record. |
| `alexandria[].capability` | Name of the service capability invoked, such as intellectual-property/trademark_status. |
| `alexandria[].error.code` | Machine-readable string error code identifying validation or processing failures. |
| `alexandria[].error.message` | Plain-text explanation describing why the request failed validation or execution. |
| `alexandria[].error.status` | Numeric HTTP error code associated with the processing failure, such as 400. |
| `alexandria[].provider` | Identifier string for the source provider system, such as uspto-gov. |
| `alexandria[].workflowRunId` | UUID tracking the execution run of the request workflow. |

### Notes

- You must provide exactly one parameter: either `serial_number` (an 8-digit string) or `registration_number` (a 6- to 8-digit string).
- If you do not have a serial or registration number, search by text or owner using [uspto/trademark-search](/apis/uspto/trademark-search).
- To view recorded assignments, conveyances, or changes of ownership for a mark, use [uspto/assignments](/apis/uspto/assignments).
- Data comes from USPTO and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/uspto/trademark-status.json`](../../../catalog/models/uspto/trademark-status.json) · Store page: https://www.sandbase.ai/model/uspto/trademark-status
