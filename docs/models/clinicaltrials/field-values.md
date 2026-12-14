# ClinicalTrials.gov Field Values API: pricing, parameters and code examples

`clinicaltrials/field-values` · data API · ClinicalTrials.gov · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

You need the valid values of a registry field or the distribution of a field across all studies.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "clinicaltrials/field-values", "fields": ["[]"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('clinicaltrials/field-values', {'fields': ['[]']})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("clinicaltrials/field-values", {
  "fields": [
    "[]"
  ]
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "clinicaltrials/field-values", sandbase.Params{
	"fields": []any{"[]"},
})
```

Same call via the path form: `POST /v1/api/clinicaltrials/field-values` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `fields` | array | yes | Field pieces, e.g. ["OverallStatus", "Phase"]. Unknown names fail with invalid_input.  |

## Details

Registry-wide value statistics for up to 20 field pieces (GET /api/v2/stats/field/values): for enums and strings the distinct values with study counts, for dates and integers min/max, for booleans true/false counts, plus how many studies lack the field. Use it to learn the exact enum values (OverallStatus, Phase, StudyType, DateType, ...) accepted by search filters and Essie expressions.

### When to use

You need the valid values of a registry field or the distribution of a field across all studies.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/clinicaltrials/field-values" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"fields": ["[]"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `fields` | array<string> | Yes | Field pieces, e.g. ["OverallStatus", "Phase"]. Unknown names fail with invalid_input. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "api_url": "https://clinicaltrials.gov/api/v2/stats/field/values?fields=OverallStatus,Phase,StudyType",
  "fields": [
    {
      "field": "protocolSection.statusModule.overallStatus",
      "missing_studies_count": 0,
      "piece": "OverallStatus",
      "stats": {},
      "top_values": [
        {
          "studies_count": 330531,
          "value": "COMPLETED"
        }
      ],
      "type": "ENUM",
      "unique_values_count": 14
    }
  ],
  "observed_at_ms": 1790705156544
}
```

### Notes

- Data comes from ClinicalTrials.gov and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/clinicaltrials/field-values.json`](../../../catalog/models/clinicaltrials/field-values.json) · Store page: https://www.sandbase.ai/model/clinicaltrials/field-values
