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

Returns the complete FoodData Central record for a single food item, including its full per-100 g nutrient profile, portion gram weights, and category metadata. The request requires either an FDC identifier or a USDA food details web URL.

### Use cases

- Displaying the full nutrition facts panel and portion weight equivalents for a food selected from a search query.
- Calculating dietary intake totals by multiplying 100 g nutrient values against portion gram weights.
- Reviewing component survey input foods and recipe breakdowns for Survey (FNDDS) items.
- Fetching structured nutrient data by extracting the food ID directly from a pasted USDA portal link.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/usda-fooddata/get-food" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"fdc_id": 2705709}'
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
  "observed_at_ms": 1797262635218,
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

### Response fields

| Field | Meaning |
|---|---|
| `fdc_id` | Unique integer identifier for the food record in FoodData Central. |
| `data_type` | Classification of the food dataset, such as "Survey (FNDDS)", "Foundation", or "Branded". |
| `description` | The standard descriptive name of the food. |
| `nutrients[].name` | Name of the nutrient, such as "Protein" or "Total lipid (fat)". |
| `nutrients[].value` | Measured or calculated amount of the nutrient per 100 grams of food. |
| `nutrients[].unit` | Unit of measurement for the nutrient value, such as "g" or "mg". |
| `portions[].description` | Standard or household portion description, such as "1 slice" or "1 cup, shredded". |
| `portions[].gram_weight` | Total weight in grams for the specified portion description. |
| `survey.input_foods[].description` | Name of an underlying component food used to calculate the survey item's nutrient profile. |

### Notes

- Provide either `fdc_id` or `url` in the request body; invalid or nonexistent IDs return a `not_found` error.
- All values in `nutrients[]` are standardized per 100 grams; multiply these values by `portions[].gram_weight` divided by 100 to calculate nutrients for specific serving sizes.
- To find IDs before calling this endpoint, use [usda-fooddata/search-foods](/apis/usda-fooddata/search-foods) or [usda-fooddata/search-foods-by-nutrient](/apis/usda-fooddata/search-foods-by-nutrient).
- Data comes from USDA FoodData and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/usda-fooddata/get-food.json`](../../../catalog/models/usda-fooddata/get-food.json) · Store page: https://www.sandbase.ai/model/usda-fooddata/get-food
