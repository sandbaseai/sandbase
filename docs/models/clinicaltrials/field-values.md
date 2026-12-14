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
  -d '{"model": "clinicaltrials/field-values", "fields": ["OverallStatus", "Phase"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('clinicaltrials/field-values', {'fields': ['OverallStatus', 'Phase']})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("clinicaltrials/field-values", {
  "fields": [
    "OverallStatus",
    "Phase"
  ]
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "clinicaltrials/field-values", sandbase.Params{
	"fields": []any{"OverallStatus", "Phase"},
})
```

Same call via the path form: `POST /v1/api/clinicaltrials/field-values` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `fields` | array | yes | Field pieces, e.g. ["OverallStatus", "Phase"]. Unknown names fail with invalid_input.  |

## Details

This API returns registry-wide value statistics and distributions for specified ClinicalTrials.gov study fields. It requires a list of field pieces, such as enum or attribute names, supporting up to 20 fields per request. Responses provide distinct values, study frequency counts, data types, and counts of studies missing each field.

### Use cases

- Discover valid enum values to build exact filter queries in clinicaltrials/search.
- Measure the distribution and frequency of trial phases across all registered studies.
- Check how many registered studies omit a specific metadata field.
- Validate accepted syntax and terms before building Essie search expressions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/clinicaltrials/field-values" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"fields": ["OverallStatus", "Phase"]}'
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
  "api_url": "https://clinicaltrials.gov/api/v2/stats/field/values?fields=OverallStatus,Phase",
  "fields": [
    {
      "field": "protocolSection.statusModule.overallStatus",
      "missing_studies_count": 0,
      "piece": "OverallStatus",
      "stats": {},
      "top_values": [
        {
          "studies_count": 338062,
          "value": "COMPLETED"
        }
      ],
      "type": "ENUM",
      "unique_values_count": 14
    }
  ],
  "observed_at_ms": 1797263017060
}
```

### Response fields

| Field | Meaning |
|---|---|
| `api_url` | The full ClinicalTrials.gov API URL that was queried. |
| `observed_at_ms` | Unix timestamp in milliseconds recording when the field statistics were calculated. |
| `fields[].piece` | The short field identifier specified in the request, such as "OverallStatus" or "Phase". |
| `fields[].field` | The full JSON path of the field within a study record schema. |
| `fields[].type` | The data type of the field, such as "ENUM". |
| `fields[].missing_studies_count` | The number of studies across the entire registry that do not populate this field. |
| `fields[].unique_values_count` | The total number of distinct values found for this field across all studies. |
| `fields[].top_values[].value` | A distinct value recorded for the field, such as an enum name. |
| `fields[].top_values[].studies_count` | The number of studies in the registry that contain this exact value. |

### Notes

- The request parameter fields accepts an array of up to 20 field piece names.
- Supplying unlisted or mistyped field names will return an invalid_input error.
- Returned enum names can be used directly as filter values when querying [clinicaltrials/search](/apis/clinicaltrials/search).
- Data comes from ClinicalTrials.gov and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/clinicaltrials/field-values.json`](../../../catalog/models/clinicaltrials/field-values.json) · Store page: https://www.sandbase.ai/model/clinicaltrials/field-values
