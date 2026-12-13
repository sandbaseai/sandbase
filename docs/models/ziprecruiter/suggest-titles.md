# ZipRecruiter Suggest Titles API: pricing, parameters and code examples

`ziprecruiter/suggest-titles` · data API · ZipRecruiter · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Normalize free text into a title ZipRecruiter knows before search_jobs or salary.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ziprecruiter/suggest-titles", "prefix": "Austin, T"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ziprecruiter/suggest-titles', {'prefix': 'Austin, T'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ziprecruiter/suggest-titles", {
  "prefix": "Austin, T"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ziprecruiter/suggest-titles", sandbase.Params{
	"prefix": "Austin, T",
})
```

Same call via the path form: `POST /v1/api/ziprecruiter/suggest-titles` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `prefix` | string | yes | Prefix.  |

## Details

ZipRecruiter job title autocomplete (suggest_queries_v2): up to 10 title suggestions for a prefix.

### When to use

Normalize free text into a title ZipRecruiter knows before search_jobs or salary. An unknown prefix returns an empty list.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ziprecruiter/suggest-titles" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"prefix": "Austin, T"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `prefix` | string | Yes | Prefix. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "observed_at_ms": 1797168238269,
  "prefix": "Austin, T",
  "suggestions": [
    {
      "label": "austin texas",
      "value": "austin texas"
    }
  ]
}
```

### Notes

- Data comes from ZipRecruiter through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ziprecruiter/suggest-titles.json`](../../../catalog/models/ziprecruiter/suggest-titles.json) · Store page: https://www.sandbase.ai/model/ziprecruiter/suggest-titles
