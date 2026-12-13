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

Retrieves the complete FoodData Central record for a single food item, including its per-100 g nutrient breakdown, portion measurements, and product details. The endpoint requires either a numeric FoodData Central ID (`fdc_id`) or a food-details URL (`url`). Missing optional attributes resolve to null, while invalid identifiers return a not found response.

### Use cases

- Look up full nutrient breakdowns and portion gram weights for an item identified using search endpoints.
- Retrieve package details, ingredient lists, and serving sizes for branded products using their FDC ID.
- Fetch ontology mappings, such as FoodOn and NCBI taxon terms, for reference and foundation foods.
- Extract nutrient conversion factors and derivation sources for research and dietary modeling.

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

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique execution identifier assigned to the capability operation. |
| `alexandria[].capability` | Identifier of the executed capability within the service. |
| `alexandria[].error.code` | Error code string describing the failure type when a request cannot be fulfilled. |
| `alexandria[].error.message` | Plain-text explanation describing why the request or input parameters failed validation. |
| `alexandria[].error.status` | HTTP-style status code representing the result of the capability execution. |
| `alexandria[].provider` | Identifier indicating the upstream service endpoint domain. |

### Notes

- Requests require either `fdc_id` or `url`; omitting both results in an `invalid_option` error.
- FDC IDs can be discovered by querying [usda-fooddata/search-foods](/apis/usda-fooddata/search-foods) or [usda-fooddata/search-foods-by-nutrient](/apis/usda-fooddata/search-foods-by-nutrient).
- Section-header rows without numeric values are excluded from nutrient lists, and foundation food sample records are summarized as an `analyses` count.
- Data comes from USDA FoodData and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/usda-fooddata/get-food.json`](../../../catalog/models/usda-fooddata/get-food.json) · Store page: https://www.sandbase.ai/model/usda-fooddata/get-food
