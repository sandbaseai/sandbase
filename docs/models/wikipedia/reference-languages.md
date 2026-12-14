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

This API returns the full list of languages associated with at least one Wikimedia project. It requires no path parameters, query parameters, or request body. The response provides language codes, English names, native autonyms, and text writing directions.

### Use cases

- Populate language selector menus in multi-language Wikipedia client applications.
- Apply correct text direction rules (left-to-right or right-to-left) to user interface containers based on selected language.
- Validate language code strings before dispatching queries to language-specific Wikipedia endpoints.
- Map Wikimedia language identifiers to project names alongside [wikipedia/reference-projects](/apis/wikipedia/reference-projects).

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

### Response fields

| Field | Meaning |
|---|---|
| `[]` | Top-level array containing language metadata objects. |
| `[].identifier` | The Wikimedia language code, consisting of two or three lowercase letters, occasionally with a hyphenated dialect suffix (e.g., 'gag', 'zh-yue'). |
| `[].name` | The standard English name of the language. |
| `[].alternate_name` | The autonym or native-script name of the language. |
| `[].direction` | The script reading direction, returning 'ltr' for left-to-right or 'rtl' for right-to-left. |

### Notes

- The endpoint accepts an empty request with no parameters or payload.
- Results are not paginated; all supported languages are returned in a single array.
- Language codes returned by this endpoint can be used with [wikipedia/reference-projects](/apis/wikipedia/reference-projects) to construct project domains and targets.
- Data comes from Wikipedia and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/wikipedia/reference-languages.json`](../../../catalog/models/wikipedia/reference-languages.json) · Store page: https://www.sandbase.ai/model/wikipedia/reference-languages
