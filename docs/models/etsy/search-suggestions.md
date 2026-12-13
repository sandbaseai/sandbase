# Etsy Search Suggestions API: pricing, parameters and code examples

`etsy/search-suggestions` · data API · Etsy · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Expand or normalize a shopping query before looking for listings elsewhere.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "etsy/search-suggestions", "query": "ceramic mug"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('etsy/search-suggestions', {'query': 'ceramic mug'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("etsy/search-suggestions", {
  "query": "ceramic mug"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "etsy/search-suggestions", sandbase.Params{
	"query": "ceramic mug",
})
```

Same call via the path form: `POST /v1/api/etsy/search-suggestions` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `query` | string | yes | Search text; must contain a non-whitespace character.  |

## Details

Etsy's search-box query completions for a text prefix or phrase, with the simplified query terms Etsy derived. Returns query strings, not listings.

### When to use

Expand or normalize a shopping query before looking for listings elsewhere. Keyword search itself is not available from this program.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/etsy/search-suggestions" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "ceramic mug"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | Search text; must contain a non-whitespace character. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 11,
  "observed_at_ms": 1789767421762,
  "query": "ceramic mug",
  "simplified_queries": [
    "ceramic"
  ],
  "suggestions": [
    {
      "categories": [],
      "query": "ceramic mug",
      "search_url": "https://www.etsy.com/search?q=ceramic+mug"
    }
  ]
}
```

### Notes

- Data comes from Etsy through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/etsy/search-suggestions.json`](../../../catalog/models/etsy/search-suggestions.json) · Store page: https://www.sandbase.ai/model/etsy/search-suggestions
