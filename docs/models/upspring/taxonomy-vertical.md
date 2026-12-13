# Upspring Taxonomy Vertical API: pricing, parameters and code examples

`upspring/taxonomy-vertical` · data API · Upspring · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.001 per call · **Modes:** sync

Use, free, before filtering ads by persona, hook or another dimension: lists the valid ids in one vertical.

## Pricing

- **$0.001 per call** (USD)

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

{data: vertical}: its categories and the dimension vocabularies (hook archetypes, personas, mechanisms, funnel stages and more) used in that vertical.

### When to use

Use, free, before filtering ads by persona, hook or another dimension: lists the valid ids in one vertical.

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

### Notes

- Data comes from Upspring through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/upspring/taxonomy-vertical.json`](../../../catalog/models/upspring/taxonomy-vertical.json) · Store page: https://www.sandbase.ai/model/upspring/taxonomy-vertical
