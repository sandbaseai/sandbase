# Companies House Insolvency API: pricing, parameters and code examples

`companies-house/insolvency` · data API · Companies House · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Read published insolvency cases for a company with an available insolvency page.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "companies-house/insolvency", "company_number": "00445790"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('companies-house/insolvency', {'company_number': '00445790'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("companies-house/insolvency", {
  "company_number": "00445790"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "companies-house/insolvency", sandbase.Params{
	"company_number": "00445790",
})
```

Same call via the path form: `POST /v1/api/companies-house/insolvency` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `company_number` | string | yes | Eight-character company number, retaining prefixes and leading zeros. Pattern: ^[A-Z0-9]{8}$.  |

## Details

Read published insolvency cases for a company with an available insolvency page. An unavailable route is not evidence of no cases.

### When to use

Read published insolvency cases for a company with an available insolvency page. An unavailable route is not evidence of no cases.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/companies-house/insolvency" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_number": "00445790"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company_number` | string | Yes | Eight-character company number, retaining prefixes and leading zeros. Pattern: ^[A-Z0-9]{8}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "e11dbb5b7e105dbab863d9bb2cb382e3969b3ef48a215f3db9fe49b0c3438148",
      "capability": "companies/insolvency",
      "error": {
        "code": "provider_unavailable",
        "message": "We couldn’t complete this request. Please try again later.",
        "retryAfterSeconds": 2,
        "status": 503
      },
      "feedbackRef": "aLaSPbFgqSO",
      "feedbackToken": "v1.WyJlMTFkYmI1YjdlMTA1ZGJhYjg2M2Q5YmIyY2IzODJlMzk2OWIzZWY0OGEyMTVmM2RiOWZlNDliMGMzNDM4MTQ4IiwiZmluZC1hbmQtdXBkYXRlLWNvbXBhbnktaW5mb3JtYXRpb24tc2VydmljZS1nb3...",
      "provider": "find-and-update-company-information-service-gov-uk",
      "providerRequestId": "488dff9a-c329-4ba9-8879-a83d8f92afdc",
      "workflowRunId": "488dff9a-c329-4ba9-8879-a83d8f92afdc"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from Companies House through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/companies-house/insolvency.json`](../../../catalog/models/companies-house/insolvency.json) · Store page: https://www.sandbase.ai/model/companies-house/insolvency
