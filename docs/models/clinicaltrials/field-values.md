# ClinicalTrials.gov Field Values API: pricing, parameters and code examples

`clinicaltrials/field-values` · data API · ClinicalTrials.gov · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

You need the valid values of a registry field or the distribution of a field across all studies.

## Pricing

- **$0.01 per call** (USD)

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "9194b114eac4cf63404d3e5441a0654a0a8ded05ecad660f41ebbfdfab5a2f54",
      "capability": "clinical-trials/field_values",
      "error": {
        "code": "invalid_option",
        "message": "clinicaltrials-gov/field_values: data/fields/0 must match pattern \"^[A-Za-z][A-Za-z0-9]*$\".",
        "status": 400
      },
      "feedbackRef": "aJlGleE6tr2",
      "feedbackToken": "v1.WyI5MTk0YjExNGVhYzRjZjYzNDA0ZDNlNTQ0MWEwNjU0YTBhOGRlZDA1ZWNhZDY2MGY0MWViYmZkZmFiNWEyZjU0IiwiY2xpbmljYWx0cmlhbHMtZ292IiwiY2xpbmljYWwtdHJpYWxzL2ZpZWxkX3ZhbH...",
      "provider": "clinicaltrials-gov"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from ClinicalTrials.gov through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/clinicaltrials/field-values.json`](../../../catalog/models/clinicaltrials/field-values.json) · Store page: https://www.sandbase.ai/model/clinicaltrials/field-values
