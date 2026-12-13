# USDA FoodData Search Foods by Nutrient API: pricing, parameters and code examples

`usda-fooddata/search-foods-by-nutrient` · data API · USDA FoodData Central · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To find which foods have data for a specific nutrient, or the richest sources of it; `get_food` then gives the full record.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "usda-fooddata/search-foods-by-nutrient", "nutrient_id": 10}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('usda-fooddata/search-foods-by-nutrient', {'nutrient_id': 10})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("usda-fooddata/search-foods-by-nutrient", {
  "nutrient_id": 10
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "usda-fooddata/search-foods-by-nutrient", sandbase.Params{
	"nutrient_id": 10,
})
```

Same call via the path form: `POST /v1/api/usda-fooddata/search-foods-by-nutrient` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | Page.  |
| `page_size` | number |  | Page size.  |
| `data_types` | array |  | Restrict to these data types; omitted means all.  |
| `nutrient_id` | number | yes | FoodData Central nutrient id (from `list_nutrients`): 1176 Biotin, 1096 Chromium, 1102 Molybdenum, 1100 Iodine, 1210 Tryptophan, 1003 Protein, 1051 Water.  |
| `sort_direction` | string |  | Order by nutrient value; the portal's default is descending (richest first).  |

## Details

Nutrient-centric search (POST /portal-data/external/nutrientList/search, the web portal's 'Nutrient search'): the foods that carry a value for one nutrient, ranked by amount per 100 g, optionally restricted to data types. Takes the nutrient id from `list_nutrients` (e.g. 1176 Biotin, 1096 Chromium, 1102 Molybdenum, 1100 Iodine, 1210 Tryptophan, 1051 Water), not the nutrient number. Returns the nutrient's reference identity and unit, the matching foods with their FDC id, data type, native identifier (NDB number, UPC/GTIN or food code), value and the portal's household measure, plus `counts_by_data_type` (matching foods per data type across all types). This is the tool for coverage questions: which Foundation or SR Legacy foods have biotin at all. An unknown nutrient id is `not_found`; a nutrient no food carries is a valid empty result. 25 results per page by default (1-100).

### When to use

To find which foods have data for a specific nutrient, or the richest sources of it; `get_food` then gives the full record.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/usda-fooddata/search-foods-by-nutrient" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"nutrient_id": 10}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `data_types` | array<string> | No | Restrict to these data types; omitted means all. |
| `nutrient_id` | number | Yes | FoodData Central nutrient id (from `list_nutrients`): 1176 Biotin, 1096 Chromium, 1102 Molybdenum, 1100 Iodine, 1210 Tryptophan, 1003 Protein, 1051 Water. |
| `page` | number | No | Page. |
| `page_size` | number | No | Page size. |
| `sort_direction` | string | No | Order by nutrient value; the portal's default is descending (richest first). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "06400cc7a4865c81a1ca958aa66d306c4cfc987af794b243ff0638bb715ea84f",
      "capability": "foods/search_foods_by_nutrient",
      "error": {
        "code": "not_found",
        "message": "nutrient id 10 is not in FoodData Central's nutrient list (use list_nutrients)",
        "status": 404
      },
      "feedbackRef": "agpOho-gYJs",
      "feedbackToken": "v1.WyIwNjQwMGNjN2E0ODY1YzgxYTFjYTk1OGFhNjZkMzA2YzRjZmM5ODdhZjc5NGIyNDNmZjA2MzhiYjcxNWVhODRmIiwiZmRjLW5hbC11c2RhLWdvdiIsImZvb2RzL3NlYXJjaF9mb29kc19ieV9udXRyaW...",
      "nextStep": {
        "ifNotFound": {
          "call": {
            "capability": "report-missing-data",
            "options": {
              "need": "<exactly what data you needed>",
              "tried": [
                {
                  "input": "<exactly what you asked it>",
                  "outcome": "<what came back, or how it failed>",
                  "used": "<what you used>"
                }
              ]
            },
            "provider": "firecrawl"
          },
          "note": "If you have already tried everything you could to find this data and still could not find it, you can report it with firecrawl/report-missing-data. It is free."
        }
      },
      "provider": "fdc-nal-usda-gov",
      "providerRequestId": "14cb15ee-a2e4-49df-b1d8-a24ec8d037d1",
      "workflowRunId": "14cb15ee-a2e4-49df-b1d8-a24ec8d037d1"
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
Machine-readable: [`catalog/models/usda-fooddata/search-foods-by-nutrient.json`](../../../catalog/models/usda-fooddata/search-foods-by-nutrient.json) · Store page: https://www.sandbase.ai/model/usda-fooddata/search-foods-by-nutrient
