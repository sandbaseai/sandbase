# USDA FoodData List Nutrients API: pricing, parameters and code examples

`usda-fooddata/list-nutrients` · data API · USDA FoodData Central · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To find a nutrient id or unit before `search_foods_by_nutrient`, or to see which nutrients the database tracks at all.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

Returns the complete reference list of all nutrients tracked in the USDA FoodData Central database. It accepts an optional text query to filter entries by name, short name, or nutrient number. When omitted, the endpoint returns all 267 available nutrient records.

### Use cases

- Look up nutrient IDs required by the search foods by nutrient endpoint.
- Verify the measurement units and standard rounding precision used for specific nutrients.
- Filter the nutrient directory by name to check if an amino acid or trace mineral is tracked.
- Build local dropdown menus or autocomplete inputs for dietary logging tools.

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

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of nutrient objects returned in the current response. |
| `nutrients[].id` | The internal integer identifier for the nutrient, used as an input parameter for nutrient-based searches. |
| `nutrients[].number` | The public FoodData Central reference code for the nutrient, formatted as a numeric string. |
| `nutrients[].name` | The full descriptive name of the nutrient. |
| `nutrients[].shortest_name` | The abbreviated or common display label for the nutrient. |
| `nutrients[].unit` | The unit of measurement used for reporting values, such as 'g' or 'kcal'. |
| `nutrients[].decimals` | The standard number of decimal places used when displaying this nutrient's value. |
| `nutrients[].rank` | An integer sorting value determining display order on standardized nutritional reports. |
| `total` | The total number of matching nutrients available in the database. |

### Notes

- The `query` parameter performs a case-insensitive substring search against nutrient names, short names, and nutrient numbers.
- If a search term yields no matches, the API returns a 200 response with an empty `nutrients` array and `count` set to 0.
- Nutrient `id` values retrieved from this list can be passed directly to [usda-fooddata/search-foods-by-nutrient](/apis/usda-fooddata/search-foods-by-nutrient) to find foods containing specific thresholds.
- Data comes from USDA FoodData and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/usda-fooddata/list-nutrients.json`](../../../catalog/models/usda-fooddata/list-nutrients.json) · Store page: https://www.sandbase.ai/model/usda-fooddata/list-nutrients
