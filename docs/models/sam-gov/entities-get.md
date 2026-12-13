# SAM.gov Entities Get API: pricing, parameters and code examples

`sam-gov/entities-get` · data API · SAM.gov · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

You have UEIs or CAGE codes and want the registration records.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sam-gov/entities-get"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sam-gov/entities-get', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sam-gov/entities-get", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sam-gov/entities-get", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/sam-gov/entities-get` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `uei_sam` | array |  | One to ten UEIs.  |
| `cage_code` | array |  | One to ten CAGE codes.  |

## Details

This API retrieves SAM.gov entity registration records, including core entity data, assertions, and points of contact. Requests require at least one input identifier list: either one to ten UEIs or one to ten CAGE codes. Identifiers without a matching public registration are listed separately in the response.

### Use cases

- Look up complete registration records and assertions for a known vendor using its Unique Entity Identifier (UEI).
- Retrieve core data and points of contact for up to ten entities using their CAGE codes in a single request.
- Validate business structure, NAICS classifications, and government registration data before issuing contracts.
- Verify whether a list of partner or subcontractor CAGE codes have active public records on SAM.gov.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sam-gov/entities-get" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cage_code` | array<string> | No | One to ten CAGE codes. |
| `uei_sam` | array<string> | No | One to ten UEIs. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "b5acaf7015e4b9684759fbf9e74d556d9b4cf5ab3e4ede881237d3bba1e9394f",
      "capability": "opportunities/entities_get",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: give uei_sam or cage_code",
        "status": 400
      },
      "feedbackRef": "aL78vE5zmaY",
      "feedbackToken": "v1.WyJiNWFjYWY3MDE1ZTRiOTY4NDc1OWZiZjllNzRkNTU2ZDliNGNmNWFiM2U0ZWRlODgxMjM3ZDNiYmExZTkzOTRmIiwic2FtLWdvdiIsIm9wcG9ydHVuaXRpZXMvZW50aXRpZXNfZ2V0IiwxNzk3MTUwNj...",
      "provider": "sam-gov",
      "providerRequestId": "9876fdb0-b2ab-4b0f-af74-807be932306e",
      "workflowRunId": "9876fdb0-b2ab-4b0f-af74-807be932306e"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique internal identifier for the execution record. |
| `alexandria[].capability` | The specific service capability executed, such as opportunities/entities_get. |
| `alexandria[].error.code` | Standard error code string identifying the issue encountered during execution. |
| `alexandria[].error.message` | Detailed message explaining why the query failed, such as missing required inputs. |
| `alexandria[].error.status` | HTTP status code representing the outcome of the capability request. |
| `alexandria[].provider` | The data provider identifier handling the request. |
| `alexandria[].workflowRunId` | Unique tracking ID for the workflow run handling the query. |

### Notes

- Every request requires either uei_sam or cage_code containing between 1 and 10 identifier strings; sending an empty object results in an invalid_option error.
- If none of the supplied identifiers have public entity registrations, the API fails with a not_found error.
- To find entity identifiers by name, location, or keyword instead of direct ID lookup, use [sam-gov/entities-search](/apis/sam-gov/entities-search).
- Data comes from SAM.gov and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sam-gov/entities-get.json`](../../../catalog/models/sam-gov/entities-get.json) · Store page: https://www.sandbase.ai/model/sam-gov/entities-get
