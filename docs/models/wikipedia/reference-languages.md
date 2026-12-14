# Wikipedia Reference Languages API: pricing, parameters and code examples

`wikipedia/reference-languages` · data API · Wikipedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.001 per call · **Modes:** sync

List the language codes Wikimedia projects use, with names and writing direction, to choose the language option or build a project identifier.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.001)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "wikipedia/reference-languages"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('wikipedia/reference-languages', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("wikipedia/reference-languages", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "wikipedia/reference-languages", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/wikipedia/reference-languages` with the body above minus `model`.

## Details

Every language with at least one Wikimedia project.

### When to use

List the language codes Wikimedia projects use, with names and writing direction, to choose the language option or build a project identifier. Codes are two or three letters, sometimes with a suffix (zh-yue). Free.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/wikipedia/reference-languages" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
[
  {
    "alternate_name": "Gagauz",
    "direction": "ltr",
    "identifier": "gag",
    "name": "Gagauz"
  }
]
```

### Notes

- Data comes from Wikipedia and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/wikipedia/reference-languages.json`](../../../catalog/models/wikipedia/reference-languages.json) · Store page: https://www.sandbase.ai/model/wikipedia/reference-languages
