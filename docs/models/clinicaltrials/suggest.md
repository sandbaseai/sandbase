# ClinicalTrials.gov Suggest API: pricing, parameters and code examples

`clinicaltrials/suggest` · data API · ClinicalTrials.gov · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Normalize a drug, condition, sponsor or facility name to the spelling the registry uses before searching.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "clinicaltrials/suggest", "input": "pembro"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('clinicaltrials/suggest', {'input': 'pembro'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("clinicaltrials/suggest", {
  "input": "pembro"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "clinicaltrials/suggest", sandbase.Params{
	"input": "pembro",
})
```

Same call via the path form: `POST /v1/api/clinicaltrials/suggest` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `input` | string | yes | Prefix or partial name, e.g. "pembro".  |
| `dictionary` | string |  | Dictionary.  |

## Details

Autocomplete a prefix against one registry dictionary (GET /api/int/suggest): Condition, InterventionName, LeadSponsorName or LocationFacility. Returns the registry's suggestion strings, which can be used verbatim as search terms. An empty list is a legitimate answer for an unknown prefix.

### When to use

Normalize a drug, condition, sponsor or facility name to the spelling the registry uses before searching.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/clinicaltrials/suggest" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"input": "pembro"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `dictionary` | string | No | Dictionary. |
| `input` | string | Yes | Prefix or partial name, e.g. "pembro". |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "api_url": "https://clinicaltrials.gov/api/int/suggest?input=pembro&dictionary=InterventionName",
  "count": 5,
  "dictionary": "InterventionName",
  "input": "pembro",
  "observed_at_ms": 1790705152983,
  "suggestions": [
    "Pembrolizumab"
  ]
}
```

### Notes

- Data comes from ClinicalTrials.gov through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/clinicaltrials/suggest.json`](../../../catalog/models/clinicaltrials/suggest.json) · Store page: https://www.sandbase.ai/model/clinicaltrials/suggest
