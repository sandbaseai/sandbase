# Firecrawl Trends Suggestions API: pricing, parameters and code examples

`firecrawl/trends-suggestions` · data API · Firecrawl · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.001 per call · **Modes:** sync

Disambiguate a term (Apple the company vs the fruit) before comparing interest.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.001)`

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

This API retrieves Knowledge Graph topic suggestions and identifiers for a partial or complete search query. It requires a single string parameter containing the term to look up. The resulting entity IDs can be used in downstream trends queries to track interest across topic variants and languages rather than literal search terms.

### Use cases

- Disambiguate terms with multiple meanings, such as separating a company name from a generic word, before comparing search metrics.
- Resolve entity identifiers to pass into trend tracking endpoints for aggregate topic analysis.
- Build search auto-suggest dropdowns that map partial user inputs to recognized Knowledge Graph topics.
- Check whether a specific brand, place, or concept has an established Knowledge Graph topic entry.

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

### Response fields

| Field | Meaning |
|---|---|
| `observed_at_ms` | Unix timestamp in milliseconds indicating when the suggestion data was retrieved. |
| `query` | The search term or prefix that was submitted in the request. |
| `suggestions` | List of matching Knowledge Graph topics found for the query term. |

### Notes

- The `query` parameter accepts both full words and partial strings for autocompletion.
- The `suggestions` array returns empty if no recognized entities or topics match the submitted query string.
- Data comes from Firecrawl Trends and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/firecrawl/trends-suggestions.json`](../../../catalog/models/firecrawl/trends-suggestions.json) · Store page: https://www.sandbase.ai/model/firecrawl/trends-suggestions
