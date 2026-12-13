# Nike Suggestions API: pricing, parameters and code examples

`nike/suggestions` · data API · Nike · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Autocomplete or popular searches; call before search when the query is uncertain.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nike/suggestions"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('nike/suggestions', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("nike/suggestions", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "nike/suggestions", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/nike/suggestions` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `text` | string |  | Text.  |
| `count` | number |  | Count.  |
| `country` | string |  | Country.  |
| `language` | string |  | Language.  |

## Details

Popular Nike US searches, or autocomplete suggestions for the supplied text.

### When to use

Autocomplete or popular searches; call before search when the query is uncertain.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/nike/suggestions" \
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
| `text` | string | No | Text. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 8,
  "country": "US",
  "language": "en",
  "observed_at_ms": 1797167849866,
  "suggestions": [
    {
      "display_text": "gifts",
      "id": "1",
      "search_text": "gifts"
    }
  ],
  "text": ""
}
```

### Notes

- Data comes from Nike through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/nike/suggestions.json`](../../../catalog/models/nike/suggestions.json) · Store page: https://www.sandbase.ai/model/nike/suggestions
