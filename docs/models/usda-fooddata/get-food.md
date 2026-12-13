# USDA FoodData Get Food API: pricing, parameters and code examples

`usda-fooddata/get-food` · data API · USDA FoodData Central · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

After `search_foods` or `search_foods_by_nutrient` returned an FDC id, or when the user pastes a food-details URL.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "usda-fooddata/get-food"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('usda-fooddata/get-food', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("usda-fooddata/get-food", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "usda-fooddata/get-food", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/usda-fooddata/get-food` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A food page URL such as https://fdc.nal.usda.gov/food-details/328637/nutrients.  |
| `fdc_id` | number |  | FoodData Central id (e.g. 328637 Cheese, cheddar; 2705709 Survey cheddar; 2672832 a Branded cracker). Give either fdc_id or url.  |

## Details

The complete FoodData Central record of one food by FDC id (GET /portal-data/external/{fdcId}, the web portal's own backend; also accepts a pasted fdc.nal.usda.gov/food-details/{fdcId}/... URL). Returns identity (data type, NDB number / FNDDS food code / GTIN-UPC, category, publication and change dates), every nutrient with its per-100 g value, unit, data points, min/max/median, derivation and source, portions with gram weights, nutrient conversion factors, ontology attributes (FoodOn, NCBI taxon), the Survey input foods, and for Branded foods the brand, ingredients, serving size and label nutrients. Section-header rows without a value (e.g. 'Proximates') and the per-sample laboratory analysis details of Foundation foods are not returned; `analyses` counts them. Missing optional fields are null. An unknown id is `not_found`.

### When to use

After `search_foods` or `search_foods_by_nutrient` returned an FDC id, or when the user pastes a food-details URL.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/usda-fooddata/get-food" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `fdc_id` | number | No | FoodData Central id (e.g. 328637 Cheese, cheddar; 2705709 Survey cheddar; 2672832 a Branded cracker). Give either fdc_id or url. |
| `url` | string | No | A food page URL such as https://fdc.nal.usda.gov/food-details/328637/nutrients. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "ef3d1ae674e648a89207d5f08d3f7a83a76f0481caa1fbff38fa3d9291a20056",
      "capability": "foods/get_food",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: fdc_id: give `fdc_id` or `url`",
        "status": 400
      },
      "feedbackRef": "a9uG-dP-XLP",
      "feedbackToken": "v1.WyJlZjNkMWFlNjc0ZTY0OGE4OTIwN2Q1ZjA4ZDNmN2E4M2E3NmYwNDgxY2FhMWZiZmYzOGZhM2Q5MjkxYTIwMDU2IiwiZmRjLW5hbC11c2RhLWdvdiIsImZvb2RzL2dldF9mb29kIiwxNzk3MTY3ODIwXQ...",
      "provider": "fdc-nal-usda-gov",
      "providerRequestId": "57804ed3-796a-4f71-8e54-59645078dfb6",
      "workflowRunId": "57804ed3-796a-4f71-8e54-59645078dfb6"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from USDA FoodData through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/usda-fooddata/get-food.json`](../../../catalog/models/usda-fooddata/get-food.json) · Store page: https://www.sandbase.ai/model/usda-fooddata/get-food
