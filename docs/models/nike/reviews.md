# Nike Reviews API: pricing, parameters and code examples

`nike/reviews` · data API · Nike · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

One page of recent public reviews; use review_summary for the histogram, review_photos for images.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nike/reviews"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('nike/reviews', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("nike/reviews", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "nike/reviews", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/nike/reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Sort.  |
| `count` | number |  | Count.  |
| `offset` | number |  | Offset.  |
| `country` | string |  | Country.  |
| `language` | string |  | Language.  |
| `style_code` | string |  | Pattern: ^[A-Z0-9]{6,12}$.  |
| `style_color` | string |  | Pattern: ^[A-Z0-9]{6,12}-[0-9]{3}$.  |

## Details

One page of recent public reviews, including related styles, fit/comfort feedback and media.

### When to use

One page of recent public reviews; use review_summary for the histogram, review_photos for images.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/nike/reviews" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `count` | number | No | Count. |
| `country` | string | No | Country. |
| `language` | string | No | Language. |
| `offset` | number | No | Offset. |
| `sort` | string | No | Sort. |
| `style_code` | string | No | Pattern: ^[A-Z0-9]{6,12}$. |
| `style_color` | string | No | Pattern: ^[A-Z0-9]{6,12}-[0-9]{3}$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 2,
  "country": "US",
  "includes_related": true,
  "language": "en",
  "next_offset": 2,
  "observed_at_ms": 1757300000000,
  "offset": 0,
  "reviews": [
    {
      "created_at_ms": 1788462292000,
      "dimensions": [
        {
          "label": "How did this product fit?",
          "labels": [
            "Runs Small"
          ],
          "value": 1
        }
      ],
      "down_votes": 0,
      "id": "1732285",
      "incentivized": false,
      "locale": "en_US",
      "media": [],
      "product_style_code": "553558",
      "product_url": "https://www.nike.com/t/air-jordan-1-low-mens-shoes-w9HO9jOz/553558-039?nikemt=true",
      "rating": 5,
      "text": "Review text omitted in fixture.",
      "title": "Example review",
      "up_votes": 0
    }
  ],
  "sort": "RECENT",
  "style_code": "IV6045",
  "total": 2454
}
```

### Notes

- Data comes from Nike and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/nike/reviews.json`](../../../catalog/models/nike/reviews.json) · Store page: https://www.sandbase.ai/model/nike/reviews
