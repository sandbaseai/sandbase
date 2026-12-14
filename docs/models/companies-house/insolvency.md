# Companies House Insolvency API: pricing, parameters and code examples

`companies-house/insolvency` · data API · Companies House · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Read published insolvency cases for a company with an available insolvency page.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "company_name": "CARILLION PLC",
  "company_number": "03782379",
  "count_summary": "1 Insolvency case",
  "observed_at_ms": 1789834000000,
  "records": [
    {
      "case_number": 1,
      "description": "Case number 1 — Compulsory liquidation",
      "fields": [
        {
          "label": "Petition date",
          "value": "15 January 2018"
        }
      ]
    }
  ],
  "returned": 1,
  "source_url": "https://find-and-update.company-information.service.gov.uk/company/03782379/insolvency",
  "state": "found"
}
```

### Notes

- Data comes from Companies House and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/companies-house/insolvency.json`](../../../catalog/models/companies-house/insolvency.json) · Store page: https://www.sandbase.ai/model/companies-house/insolvency
