# JLCPCB Parts Suggest Parts API: pricing, parameters and code examples

`jlcpcb/suggest-parts` · data API · JLCPCB · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Expand a partial part number or keyword before a search.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "jlcpcb/suggest-parts", "keyword": "STM32F1"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('jlcpcb/suggest-parts', {'keyword': 'STM32F1'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("jlcpcb/suggest-parts", {
  "keyword": "STM32F1"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "jlcpcb/suggest-parts", sandbase.Params{
	"keyword": "STM32F1",
})
```

Same call via the path form: `POST /v1/api/jlcpcb/suggest-parts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | Keyword.  |

## Details

Search-box autocomplete for a keyword prefix: the part-number and keyword completions JLCPCB's search suggests, with any category and manufacturer suggestions. Completions come back lower-cased, as the source sends them.

### When to use

Expand a partial part number or keyword before a search.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/jlcpcb/suggest-parts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "STM32F1"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Keyword. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "categories": [],
  "count": 10,
  "keyword": "STM32F1",
  "manufacturers": [],
  "observed_at_ms": 1797167833799,
  "suggestions": [
    {
      "query": "stm32f103c8t6",
      "text": "[jlcsmt]-stm32f103c8t6"
    }
  ]
}
```

### Notes

- Data comes from JLCPCB Parts through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/jlcpcb/suggest-parts.json`](../../../catalog/models/jlcpcb/suggest-parts.json) · Store page: https://www.sandbase.ai/model/jlcpcb/suggest-parts
