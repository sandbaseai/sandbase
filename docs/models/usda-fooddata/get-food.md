# USDA FoodData Get Food API: pricing, parameters and code examples

`usda-fooddata/get-food` · data API · USDA FoodData Central · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

After `search_foods` or `search_foods_by_nutrient` returned an FDC id, or when the user pastes a food-details URL.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "attributes": [
    {
      "name": "WWEIA Category description",
      "value": "Cheese"
    }
  ],
  "brand": null,
  "conversion_factors": [],
  "data_type": "Survey (FNDDS)",
  "description": "Cheese, Cheddar",
  "fdc_id": 2705709,
  "food_category": {
    "code": null,
    "description": "Cheese",
    "id": 3298966
  },
  "food_class": "Survey",
  "food_code": "14104100",
  "gtin_upc": null,
  "is_historical_reference": null,
  "label_nutrients": null,
  "last_updated": "10/31/2024",
  "ndb_number": null,
  "nutrient_count": 65,
  "nutrients": [
    {
      "analyses": null,
      "data_points": null,
      "derivation_code": null,
      "derivation_description": null,
      "max": null,
      "median": null,
      "min": null,
      "name": "Protein",
      "number": "203",
      "nutrient_id": 1003,
      "percent_daily_value": null,
      "source_description": null,
      "unit": "g",
      "value": 23.3
    }
  ],
  "observed_at_ms": 1791014877628,
  "portions": [
    {
      "amount": null,
      "data_points": null,
      "description": "1 slice",
      "gram_weight": 21,
      "id": 291559,
      "modifier": "61935",
      "unit": "undetermined"
    }
  ],
  "published_date": "10/31/2024",
  "source_url": "https://fdc.nal.usda.gov/portal-data/external/2705709",
  "survey": {
    "end_date": "12/31/2023",
    "input_foods": [
      {
        "description": "Cheese, cheddar",
        "gram_weight": 100,
        "portion_description": "NONE",
        "sr_code": "1009"
      }
    ],
    "start_date": "1/1/2021"
  },
  "total_refuse": 0,
  "url": "https://fdc.nal.usda.gov/food-details/2705709/nutrients"
}
```

### Notes

- Data comes from USDA FoodData and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/usda-fooddata/get-food.json`](../../../catalog/models/usda-fooddata/get-food.json) · Store page: https://www.sandbase.ai/model/usda-fooddata/get-food
