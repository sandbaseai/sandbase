# Nike Review Summary API: pricing, parameters and code examples

`nike/review-summary` · data API · Nike · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Rating histogram and fit/comfort summary for a style; cheaper than paging reviews.

## Pricing

- **$0.01 per call** (USD)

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "f295ecd9057081ffcc832f24f5a35d48936afd785d6a9264cd18c2d30277f1e0",
      "capability": "products/review_summary",
      "error": {
        "code": "missing_option",
        "message": "products/review_summary requires one of style_code or style_color.",
        "status": 400
      },
      "feedbackRef": "aTL62xCJZ16",
      "feedbackToken": "v1.WyJmMjk1ZWNkOTA1NzA4MWZmY2M4MzJmMjRmNWEzNWQ0ODkzNmFmZDc4NWQ2YTkyNjRjZDE4YzJkMzAyNzdmMWUwIiwibmlrZS1jb20iLCJwcm9kdWN0cy9yZXZpZXdfc3VtbWFyeSIsMTc5NzE2Nzg0OF...",
      "provider": "nike-com"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from Nike through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/nike/review-summary.json`](../../../catalog/models/nike/review-summary.json) · Store page: https://www.sandbase.ai/model/nike/review-summary
