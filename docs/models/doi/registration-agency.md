# DOI Registration Agency API: pricing, parameters and code examples

`doi/registration-agency` · data API · DOI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Triage a list of DOIs before fetching metadata: which are real, and which agency's metadata service will answer.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "doi/registration-agency", "dois": ["[]"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('doi/registration-agency', {'dois': ['[]']})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("doi/registration-agency", {
  "dois": [
    "[]"
  ]
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "doi/registration-agency", sandbase.Params{
	"dois": []any{"[]"},
})
```

Same call via the path form: `POST /v1/api/doi/registration-agency` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `dois` | array | yes | 1 to 50 DOIs.  |

## Details

The DOI Registration Agency API identifies which registration agency (such as Crossref, DataCite, or mEDRA) manages a given set of DOIs. It accepts an array of 1 to 50 DOIs and returns the registration details or status for each identifier. Use this endpoint to verify DOIs and determine where to direct subsequent metadata queries.

### Use cases

- Verify whether submitted DOI strings are actively registered before running downstream ingestion pipelines.
- Route metadata lookup jobs to the specific registration agency responsible for each DOI.
- Filter out invalid or unregistered DOIs from bibliographic reference lists.
- Categorize research outputs and datasets across Crossref, DataCite, and regional DOI agencies.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/doi/registration-agency" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"dois": ["[]"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `dois` | array<string> | Yes | 1 to 50 DOIs. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "dccea4bb10caa104705728a6ccae2ca4556a48fb91b61adf993f2543db63aef5",
      "capability": "identifiers/registration_agency",
      "error": {
        "code": "invalid_option",
        "message": "doi-org/registration_agency: data/dois/0 must NOT have fewer than 7 characters.",
        "status": 400
      },
      "feedbackRef": "ad3kShWTcKh",
      "feedbackToken": "v1.WyJkY2NlYTRiYjEwY2FhMTA0NzA1NzI4YTZjY2FlMmNhNDU1NmE0OGZiOTFiNjFhZGY5OTNmMjU0M2RiNjNhZWY1IiwiZG9pLW9yZyIsImlkZW50aWZpZXJzL3JlZ2lzdHJhdGlvbl9hZ2VuY3kiLDE3OT...",
      "provider": "doi-org"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List of response objects containing query results or error reports. |
| `alexandria[].alexandriaId` | Unique hex-encoded execution identifier for the request record. |
| `alexandria[].capability` | The internal capability string describing the operation that was performed. |
| `alexandria[].error.code` | Machine-readable error classification string if the request or parameter validation failed. |
| `alexandria[].error.message` | Human-readable explanation of why the input or request was rejected. |
| `alexandria[].error.status` | Standard HTTP error status integer returned for the failure. |
| `alexandria[].feedbackRef` | Alphanumeric reference key used for support and query diagnostics. |
| `alexandria[].provider` | Identifier of the provider system that handled the verification request. |

### Notes

- The request parameter `dois` accepts a minimum of 1 and a maximum of 50 DOI strings per call.
- Each individual DOI string must be at least 7 characters in length.
- After resolving which agency manages a DOI, retrieve its bibliographic records using [doi/metadata](/apis/doi/metadata).
- Data comes from DOI and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/doi/registration-agency.json`](../../../catalog/models/doi/registration-agency.json) · Store page: https://www.sandbase.ai/model/doi/registration-agency
