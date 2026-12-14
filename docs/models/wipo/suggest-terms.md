# WIPO Brand Database Suggest Terms API: pricing, parameters and code examples

`wipo/suggest-terms` · data API · WIPO · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To expand a goods/services keyword before search_trademarks.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "wipo/suggest-terms", "word": "foot"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('wipo/suggest-terms', {'word': 'foot'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("wipo/suggest-terms", {
  "word": "foot"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "wipo/suggest-terms", sandbase.Params{
	"word": "foot",
})
```

Same call via the path form: `POST /v1/api/wipo/suggest-terms` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `what` | string |  | What.  |
| `word` | string | yes | Prefix to complete.  |

## Details

This API retrieves autocompleted term suggestions from the WIPO Brand Database based on a search prefix. It accepts a search prefix string and an optional index category to match against classification descriptors or entity names. It returns matching classification strings along with metadata about the query.

### Use cases

- Look up standard Vienna figurative classification labels before executing trademark image searches.
- Provide real-time autocomplete suggestions for goods and services descriptions in search interfaces.
- Identify standard Nice classification terms related to specific product keywords.
- Validate classification prefix strings prior to querying the main trademark database.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/wipo/suggest-terms" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"word": "foot"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `what` | string | No | What. |
| `word` | string | Yes | Prefix to complete. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "observed_at_ms": 1797150533068,
  "suggestions": [
    {
      "term": "03.06.03 - Paws, feet, pawprints, footprints",
      "weight": 0
    }
  ],
  "total": 50,
  "what": "goodsServices",
  "word": "foot"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `observed_at_ms` | Unix timestamp in milliseconds recording when the response was observed. |
| `suggestions[]` | List of matching term suggestion objects. |
| `suggestions[].term` | The completed classification label or term string. |
| `suggestions[].weight` | Internal relevance score or ranking weight assigned to the suggestion. |
| `total` | Total count of matching suggestions available for the query. |
| `what` | The target index searched, such as goodsServices. |
| `word` | The input prefix string that was matched. |

### Notes

- Use the resulting terms to construct targeted queries in [wipo/search-trademarks](/apis/wipo/search-trademarks).
- While the API supports index parameters like brand-name or applicant, only the `goodsServices` index consistently yields suggestions; others may return zero results.
- Results default to goods and services terms if the `what` parameter is omitted from the request.
- Data comes from WIPO Brand Database and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/wipo/suggest-terms.json`](../../../catalog/models/wipo/suggest-terms.json) · Store page: https://www.sandbase.ai/model/wipo/suggest-terms
