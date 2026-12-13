# Fiscal.ai Fund Letters Detail API: pricing, parameters and code examples

`fiscal-ai/fund-letters-detail` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.03 per call · **Modes:** sync

Call for what one letter actually argued.

## Pricing

- **$0.03 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/fund-letters-detail", "letterId": "<letterId>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/fund-letters-detail', {'letterId': '<letterId>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/fund-letters-detail", {
  "letterId": "<letterId>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/fund-letters-detail", sandbase.Params{
	"letterId": "<letterId>",
})
```

Same call via the path form: `POST /v1/api/fiscal-ai/fund-letters-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `letterId` | string | yes | Letter id, from fund-letters/list.  |

## Details

This endpoint returns the extracted content and structured analysis of a specific fund letter. It requires a single letterId obtained from the fund letters discovery endpoint. The response includes the original narrative text alongside extracted investment theses and source evidence.

### Use cases

- Read the complete raw narrative written by an investment manager in a specific shareholder letter.
- Inspect extracted investment theses to verify which company mentions represent high conviction versus passing references.
- Audit the exact textual evidence used to substantiate a specific extracted thesis.
- Build an internal database of historic fund commentary mapped to unique letter identifiers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/fund-letters-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"letterId": "<letterId>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `letterId` | string | Yes | Letter id, from fund-letters/list. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "8d58f08ca1a0dcac973b21fc95bc3bd1b6bc9419f8571ed274a6fd55728c8326",
      "capability": "fund-letters/detail",
      "error": {
        "code": "invalid_option",
        "message": "Fiscal.ai rejected these options. Check the company identifiers and the event key.",
        "status": 400
      },
      "feedbackRef": "aX-hC_X6OW3",
      "feedbackToken": "v1.WyI4ZDU4ZjA4Y2ExYTBkY2FjOTczYjIxZmM5NWJjM2JkMWI2YmM5NDE5Zjg1NzFlZDI3NGE2ZmQ1NTcyOGM4MzI2IiwiZmlzY2FsLWFpIiwiZnVuZC1sZXR0ZXJzL2RldGFpbCIsMTc5NzE1MDU3Nl0.p1...",
      "provider": "fiscal-ai",
      "providerRequestId": "8561073a-e42f-488f-8d34-baf53cbd6efb"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | A list containing the execution result, metadata, and data returned for this query. |
| `alexandria[].alexandriaId` | A 64-character hexadecimal unique identifier assigned to this query response. |
| `alexandria[].capability` | The capability or route name that handled this request, set to 'fund-letters/detail'. |
| `alexandria[].provider` | The name of the upstream service provider, such as 'fiscal-ai'. |
| `alexandria[].providerRequestId` | A UUID identifying this specific transaction within the upstream provider's systems. |
| `alexandria[].feedbackToken` | A base64-encoded authentication token used to provide feedback on this query execution. |
| `alexandria[].feedbackRef` | A short alphanumeric reference code associated with the feedback token. |
| `alexandria[].error.code` | A machine-readable error code string returned when input parameters fail validation, such as 'invalid_option'. |
| `alexandria[].error.message` | A descriptive error message explaining why the letter query was rejected. |

### Notes

- You must supply a valid `letterId` string, which can be retrieved using [fiscal-ai/fund-letters-list](/apis/fiscal-ai/fund-letters-list).
- If the provided `letterId` is malformed or invalid, the API returns a 400 error status inside the `error` object with the code `invalid_option`.
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/fund-letters-detail.json`](../../../catalog/models/fiscal-ai/fund-letters-detail.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/fund-letters-detail
