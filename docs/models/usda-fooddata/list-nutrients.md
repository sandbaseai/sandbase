# USDA FoodData List Nutrients API: pricing, parameters and code examples

`usda-fooddata/list-nutrients` · data API · USDA FoodData Central · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To find a nutrient id or unit before `search_foods_by_nutrient`, or to see which nutrients the database tracks at all.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "usda-fooddata/list-nutrients"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('usda-fooddata/list-nutrients', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("usda-fooddata/list-nutrients", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "usda-fooddata/list-nutrients", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/usda-fooddata/list-nutrients` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `query` | string |  | Case-insensitive substring of the nutrient name, short name or number. Omitted returns all nutrients.  |

## Details

The FoodData Central nutrient reference list (GET /portal-data/external/fullNutrientList): every nutrient the database can report (267 entries) with its id (the key `search_foods_by_nutrient` takes), nutrient number (the public API's key), name, unit, display rank and indent level. An optional case-insensitive text filter matches the name, short name or number, so 'biotin', 'chromium', 'molybdenum' or an amino acid name return just those rows; no match is a valid empty list.

### When to use

To find a nutrient id or unit before `search_foods_by_nutrient`, or to see which nutrients the database tracks at all.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/usda-fooddata/list-nutrients" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | No | Case-insensitive substring of the nutrient name, short name or number. Omitted returns all nutrients. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 267,
  "nutrients": [
    {
      "decimals": 2,
      "id": 1051,
      "indent_level": 1,
      "is_label": false,
      "name": "Water",
      "number": "255",
      "rank": 100,
      "shortest_name": "Water",
      "unit": "g"
    }
  ],
  "observed_at_ms": 1797167820062,
  "query": null,
  "source_url": "https://fdc.nal.usda.gov/portal-data/external/fullNutrientList",
  "total": 267
}
```

### Notes

- Data comes from USDA FoodData through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/usda-fooddata/list-nutrients.json`](../../../catalog/models/usda-fooddata/list-nutrients.json) · Store page: https://www.sandbase.ai/model/usda-fooddata/list-nutrients
