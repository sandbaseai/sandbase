# Fiscal.ai Metrics Standardized by Template API: pricing, parameters and code examples

`fiscal-ai/metrics-standardized-by-template` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.001 per call · **Modes:** sync

Call rather than the full list when the template is already known - it is the only place the prose definition and the sub-component breakdown of each metric are published, which is what settles what a line actually…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.001)`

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

This API returns the standardized metric definitions, calculation formulas, and formatting metadata for a specified financial statement under a given reporting template. It requires a reporting template identifier such as 'standard' and a target statement type such as 'income-statement'. Responses include the active template label and an array of individual line items with their sub-component breakdowns.

### Use cases

- Verify the underlying components and arithmetic operations used to compute aggregate rows like Gross Profit or Operating Income.
- Display detailed plain-language accounting definitions alongside standardized financial metrics in analytics interfaces.
- Inspect formatting rules such as currency status and point-in-time classifications before rendering financial tables.
- Map standardized metric IDs to human-readable names for custom financial statement layouts.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "metrics": [
    {
      "definition": "Total income earned from a company’s core business activities, including the sale of goods or the rendering of services. Excludes income from financing, inve...",
      "headers": [],
      "isCurrency": true,
      "isPointInTime": false,
      "isTotal": false,
      "metricFormat": "number",
      "metricName": "Total Revenues",
      "standardizedMetricId": "income_statement_total_revenues",
      "subComponents": []
    }
  ],
  "reportingTemplate": "Standard"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `reportingTemplate` | The label of the reporting template used to filter the metrics, such as 'Standard'. |
| `metrics[]` | Array of standardized line items defined for the specified template and statement. |
| `metrics[].standardizedMetricId` | Unique snake_case identifier for the standardized financial metric. |
| `metrics[].metricName` | Display title of the standardized financial metric. |
| `metrics[].definition` | Prose explanation detailing what financial items and operational activities the metric includes or excludes. |
| `metrics[].isCurrency` | Boolean indicating whether the metric value represents a monetary currency amount. |
| `metrics[].isTotal` | Boolean indicating whether the metric is a calculated subtotal derived from other line items. |
| `metrics[].subComponents[]` | List of constituent metrics and arithmetic operators used to calculate the metric when isTotal is true. |
| `metrics[].subComponents[].operation` | Arithmetic operator applied to the component metric, such as '+' for addition or '-' for subtraction. |

### Notes

- The required `templateType` for a specific company can be determined by querying [fiscal-ai/company-profile](/apis/fiscal-ai/company-profile).
- To retrieve the global catalog of standardized metric IDs without calculation formulas or definitions, use [fiscal-ai/metrics-standardized](/apis/fiscal-ai/metrics-standardized).
- The `subComponents` array is empty for foundational metrics and is only populated when `isTotal` is true.
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/metrics-standardized-by-template.json`](../../../catalog/models/fiscal-ai/metrics-standardized-by-template.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/metrics-standardized-by-template
