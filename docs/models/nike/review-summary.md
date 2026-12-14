# Nike Review Summary API: pricing, parameters and code examples

`nike/review-summary` · data API · Nike · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Rating histogram and fit/comfort summary for a style; cheaper than paging reviews.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nike/review-summary"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('nike/review-summary', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("nike/review-summary", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "nike/review-summary", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/nike/review-summary` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `country` | string |  | Country.  |
| `language` | string |  | Language.  |
| `style_code` | string |  | Pattern: ^[A-Z0-9]{6,12}$.  |
| `style_color` | string |  | Pattern: ^[A-Z0-9]{6,12}-[0-9]{3}$.  |

## Details

Rating histogram and fit/comfort summaries, with direct and related review counts kept separate.

### When to use

Rating histogram and fit/comfort summary for a style; cheaper than paging reviews.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/nike/review-summary" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `country` | string | No | Country. |
| `language` | string | No | Language. |
| `style_code` | string | No | Pattern: ^[A-Z0-9]{6,12}$. |
| `style_color` | string | No | Pattern: ^[A-Z0-9]{6,12}-[0-9]{3}$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "average_rating": 4.8,
  "country": "US",
  "dimensions": [
    {
      "average": 1,
      "label": "How did this product fit?",
      "values": [
        {
          "count": 22,
          "label": "Runs Small"
        }
      ]
    }
  ],
  "direct_reviews": 3,
  "language": "en",
  "observed_at_ms": 1757300000000,
  "ratings": [
    {
      "count": 21,
      "rating": 1
    }
  ],
  "related_reviews": 2451,
  "style_code": "IV6045",
  "title": "Air Jordan 1 Low Men's Shoes",
  "total_reviews": 2454
}
```

### Notes

- Data comes from Nike and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/nike/review-summary.json`](../../../catalog/models/nike/review-summary.json) · Store page: https://www.sandbase.ai/model/nike/review-summary
