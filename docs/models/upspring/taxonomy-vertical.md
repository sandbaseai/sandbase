# Upspring Taxonomy Vertical API: pricing, parameters and code examples

`upspring/taxonomy-vertical` · data API · Upspring · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.001 per call · **Modes:** sync

Use, free, before filtering ads by persona, hook or another dimension: lists the valid ids in one vertical.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.001)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "upspring/taxonomy-vertical", "vertical": "beverages"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('upspring/taxonomy-vertical', {'vertical': 'beverages'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("upspring/taxonomy-vertical", {
  "vertical": "beverages"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "upspring/taxonomy-vertical", sandbase.Params{
	"vertical": "beverages",
})
```

Same call via the path form: `POST /v1/api/upspring/taxonomy-vertical` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `vertical` | string | yes | Vertical id from taxonomy/verticals, for example beverages.  |

## Details

This API returns the taxonomy configuration for a specified vertical, including its available subcategories and creative dimension vocabularies. It requires a single `vertical` identifier string provided in the request body. The response provides the valid IDs and labels for dimensions like personas, hook archetypes, mechanisms, and funnel stages.

### Use cases

- Look up valid persona and hook archetype IDs before filtering ads in downstream queries.
- Populate vertical-specific category and creative dimension filters in an advertising analytics UI.
- Standardize internal ad creative tagging against defined mechanisms and persuasion techniques.
- Map creative archetypes and funnel stages to beverage or industry-specific marketing campaigns.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/upspring/taxonomy-vertical" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"vertical": "beverages"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `vertical` | string | Yes | Vertical id from taxonomy/verticals, for example beverages. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "categories": [
      {
        "id": "coffee",
        "label": "Coffee"
      }
    ],
    "dimensions": {
      "archetype": [
        {
          "id": "the_refreshment_pour",
          "label": "The Refreshment Pour"
        }
      ],
      "funnel_stage": [
        {
          "id": "awareness",
          "label": "Awareness"
        }
      ],
      "hook_archetype": [
        {
          "id": "myth_correction",
          "label": "Myth correction"
        }
      ],
      "mechanism": [
        {
          "id": "reframe_trusted_as_not",
          "label": "Reframe trusted as not-trusted"
        }
      ],
      "persona": [
        {
          "id": "the_health_sipper",
          "label": "The Health Sipper"
        }
      ],
      "persuasion_technique": [
        {
          "id": "reciprocity",
          "label": "Reciprocity"
        }
      ]
    },
    "id": "beverages",
    "label": "Beverages"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.id` | The unique identifier of the requested vertical, such as beverages. |
| `data.label` | The human-readable display name of the vertical. |
| `data.categories[].id` | The unique identifier for a subcategory within the vertical. |
| `data.categories[].label` | The human-readable display name for the subcategory. |
| `data.dimensions.archetype[].id` | The unique identifier for a visual or creative archetype. |
| `data.dimensions.funnel_stage[].id` | The unique identifier for a marketing funnel stage, such as awareness or conversion. |
| `data.dimensions.hook_archetype[].id` | The unique identifier for a creative hook strategy. |
| `data.dimensions.mechanism[].id` | The unique identifier for an ad messaging or framing mechanism. |
| `data.dimensions.persona[].id` | The unique identifier for an audience persona targeted in the vertical. |
| `data.dimensions.persuasion_technique[].id` | The unique identifier for a psychological persuasion method. |

### Notes

- Valid `vertical` identifiers can be retrieved from [upspring/taxonomy-verticals](/apis/upspring/taxonomy-verticals).
- The request body must be a JSON object containing the `vertical` parameter as a string.
- The response returns the entire taxonomy set for the requested vertical at once without pagination.
- Data comes from Upspring and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/upspring/taxonomy-vertical.json`](../../../catalog/models/upspring/taxonomy-vertical.json) · Store page: https://www.sandbase.ai/model/upspring/taxonomy-vertical
