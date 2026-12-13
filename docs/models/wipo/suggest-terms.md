# WIPO Brand Database Suggest Terms API: pricing, parameters and code examples

`wipo/suggest-terms` · data API · WIPO · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To expand a goods/services keyword before search_trademarks.

## Pricing

- **$0.01 per call** (USD)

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

Autocomplete terms from the database's suggester (GET /suggest) for a prefix: goods and services class descriptions and Vienna figurative-element labels (`goodsServices`), or the brand-name / applicant indexes. In the capture only `goodsServices` returned suggestions; the other indexes answered zero results and are passed through as such.

### When to use

To expand a goods/services keyword before search_trademarks.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "observed_at_ms": 1791012788063,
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

### Notes

- Data comes from WIPO Brand Database through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/wipo/suggest-terms.json`](../../../catalog/models/wipo/suggest-terms.json) · Store page: https://www.sandbase.ai/model/wipo/suggest-terms
