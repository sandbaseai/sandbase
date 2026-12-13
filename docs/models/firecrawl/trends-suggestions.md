# Firecrawl Trends Trends Suggestions API: pricing, parameters and code examples

`firecrawl/trends-suggestions` · data API · Firecrawl · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.001 per call · **Modes:** sync

Disambiguate a term (Apple the company vs the fruit) before comparing interest.

## Pricing

- **$0.001 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "firecrawl/trends-suggestions", "query": "pizz"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('firecrawl/trends-suggestions', {'query': 'pizz'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("firecrawl/trends-suggestions", {
  "query": "pizz"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "firecrawl/trends-suggestions", sandbase.Params{
	"query": "pizz",
})
```

Same call via the path form: `POST /v1/api/firecrawl/trends-suggestions` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `query` | string | yes | Partial or full term to look up.  |

## Details

Trends topic suggestions for a partial term: Knowledge Graph topics with id, title and type (e.g. /m/0663v Pizza, Dish). Pass an id as a keyword to the other functions to measure the topic (all its names and languages) instead of the literal search term.

### When to use

Disambiguate a term (Apple the company vs the fruit) before comparing interest.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/firecrawl/trends-suggestions" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "pizz"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | Partial or full term to look up. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "observed_at_ms": 1797128261589,
  "query": "pizz",
  "suggestions": []
}
```

### Notes

- Data comes from Firecrawl Trends through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/firecrawl/trends-suggestions.json`](../../../catalog/models/firecrawl/trends-suggestions.json) · Store page: https://www.sandbase.ai/model/firecrawl/trends-suggestions
