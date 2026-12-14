# ClinicalTrials.gov Suggest API: pricing, parameters and code examples

`clinicaltrials/suggest` · data API · ClinicalTrials.gov · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Normalize a drug, condition, sponsor or facility name to the spelling the registry uses before searching.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

The ClinicalTrials.gov Suggest API provides autocomplete suggestions and standardized terms from the clinical trials registry. It accepts a search prefix alongside a target dictionary, such as Condition or InterventionName. The returned strings match the official spelling used in the registry for downstream searches.

### Use cases

- Populate autocomplete dropdowns in clinical trial search interfaces.
- Resolve informal drug abbreviations to standardized intervention names.
- Map user-entered medical conditions to recognized registry disease terms.
- Verify official lead sponsor organization names before executing study queries.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "api_url": "https://clinicaltrials.gov/api/int/suggest?input=pembro&dictionary=Condition",
  "count": 1,
  "dictionary": "Condition",
  "input": "pembro",
  "observed_at_ms": 1797167771065,
  "suggestions": [
    "Pembrolizumab"
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `api_url` | The full upstream ClinicalTrials.gov endpoint URL called to generate the suggestions. |
| `count` | The total number of suggested terms returned in the response. |
| `dictionary` | The specific registry dictionary queried, such as Condition, InterventionName, LeadSponsorName, or LocationFacility. |
| `input` | The original prefix or partial search string submitted in the request. |
| `observed_at_ms` | The Unix epoch timestamp in milliseconds when the query was executed. |
| `suggestions[]` | An array of standardized string values matching the input prefix that can be used directly as search terms. |

### Notes

- The dictionary parameter must match one of four supported registry types: Condition, InterventionName, LeadSponsorName, or LocationFacility.
- An empty suggestions array is returned when the provided prefix does not match any terms in the selected dictionary.
- Suggested terms can be fed directly into [clinicaltrials/search](/apis/clinicaltrials/search) as query parameters for accurate study retrieval.
- Data comes from ClinicalTrials.gov and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/clinicaltrials/suggest.json`](../../../catalog/models/clinicaltrials/suggest.json) · Store page: https://www.sandbase.ai/model/clinicaltrials/suggest
