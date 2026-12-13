# Fiscal.ai Metrics Standardized by Template API: pricing, parameters and code examples

`fiscal-ai/metrics-standardized-by-template` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.001 per call · **Modes:** sync

Call rather than the full list when the template is already known - it is the only place the prose definition and the sub-component breakdown of each metric are published, which is what settles what a line actually…

## Pricing

- **$0.001 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/metrics-standardized-by-template", "templateType": "standard", "statementType": "income-statement"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/metrics-standardized-by-template', {'templateType': 'standard', 'statementType': 'income-statement'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/metrics-standardized-by-template", {
  "templateType": "standard",
  "statementType": "income-statement"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/metrics-standardized-by-template", sandbase.Params{
	"templateType": "standard",
	"statementType": "income-statement",
})
```

Same call via the path form: `POST /v1/api/fiscal-ai/metrics-standardized-by-template` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `templateType` | string | yes | Reporting template, for example `standard`. A company's template is on its profile.  |
| `statementType` | string | yes | Which statement to list metrics for.  |

## Details

One metric per row, for one statement under one template. The body also carries the `reportingTemplate` it was asked for.

### When to use

Call rather than the full list when the template is already known - it is the only place the prose definition and the sub-component breakdown of each metric are published, which is what settles what a line actually includes.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/metrics-standardized-by-template" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"templateType": "standard", "statementType": "income-statement"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `templateType` | string | Yes | Reporting template, for example `standard`. A company's template is on its profile. |
| `statementType` | string | Yes | Which statement to list metrics for. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "metrics": [
    {
      "standardizedMetricId": "<standardizedMetricId>",
      "metricName": "<metricName>",
      "metricFormat": "<metricFormat>",
      "isPointInTime": false,
      "isCurrency": false,
      "isTotal": false,
      "headers": [],
      "definition": "<definition>",
      "subComponents": []
    }
  ]
}
```

### Notes

- Data comes from Fiscal.ai through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/metrics-standardized-by-template.json`](../../../catalog/models/fiscal-ai/metrics-standardized-by-template.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/metrics-standardized-by-template
