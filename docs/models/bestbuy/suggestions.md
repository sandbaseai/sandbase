# Best Buy Suggestions API: pricing, parameters and code examples

`bestbuy/suggestions` · data API · Best Buy · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Get autocomplete suggestions for a search prefix.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bestbuy/suggestions", "query": "iphone 16"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bestbuy/suggestions', {'query': 'iphone 16'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("bestbuy/suggestions", {
  "query": "iphone 16"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "bestbuy/suggestions", sandbase.Params{
	"query": "iphone 16",
})
```

Same call via the path form: `POST /v1/api/bestbuy/suggestions` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `count` | number |  | Count.  |
| `query` | string | yes | Query.  |

## Details

Get autocomplete suggestions for a search prefix.

### When to use

Get autocomplete suggestions for a search prefix.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bestbuy/suggestions" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "iphone 16"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `count` | number | No | Count. |
| `query` | string | Yes | Query. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "corrected_query": null,
  "count": 5,
  "country": "US",
  "observed_at_ms": 1788825600000,
  "query": "iphone",
  "suggestions": [
    {
      "skus": [
        "11978553"
      ],
      "text": "iphone 17"
    }
  ]
}
```

### Notes

- Data comes from Best Buy through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bestbuy/suggestions.json`](../../../catalog/models/bestbuy/suggestions.json) · Store page: https://www.sandbase.ai/model/bestbuy/suggestions
