# Fiscal.ai Metrics Standardized API: pricing, parameters and code examples

`fiscal-ai/metrics-standardized` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.001 per call · **Modes:** sync

Call to find the standardized metric id for a concept before requesting statements, rather than guessing at a name.

## Pricing

- **$0.001 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/metrics-standardized"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/metrics-standardized', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/metrics-standardized", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/metrics-standardized", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fiscal-ai/metrics-standardized` with the body above minus `model`.

## Details

One standardized metric per row, across every reporting template.

### When to use

Call to find the standardized metric id for a concept before requesting statements, rather than guessing at a name. Free, and takes no company.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/metrics-standardized" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "metrics": [
    {
      "headers": [],
      "isCurrency": true,
      "isPointInTime": false,
      "metricFormat": "number",
      "metricName": "Total Revenues",
      "reportingTemplates": [
        "Standard"
      ],
      "standardizedMetricId": "income_statement_total_revenues",
      "statementType": "Income Statement"
    }
  ]
}
```

### Notes

- Data comes from Fiscal.ai through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/metrics-standardized.json`](../../../catalog/models/fiscal-ai/metrics-standardized.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/metrics-standardized
