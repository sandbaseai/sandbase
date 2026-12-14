# npm Get Downloads API: pricing, parameters and code examples

`npm/get-downloads` · data API · npm · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Compare popularity of a few packages or get the weekly/monthly/yearly download total of one; use `get_download_range` for a daily series.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "npm/get-downloads", "packages": ["[]"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('npm/get-downloads', {'packages': ['[]']})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("npm/get-downloads", {
  "packages": [
    "[]"
  ]
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "npm/get-downloads", sandbase.Params{
	"packages": []any{"[]"},
})
```

Same call via the path form: `POST /v1/api/npm/get-downloads` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `period` | string |  | `last-day`, `last-week`, `last-month`, `last-year`, a single `YYYY-MM-DD` or a `YYYY-MM-DD:YYYY-MM-DD` range (npm caps ranges at 18 months). Counts lag the current day by 1-3 days. Pattern:…  |
| `packages` | array | yes | 1-128 package names.  |

## Details

Download counts for one or more packages over a period from npm's downloads API (`api.npmjs.org/downloads/point/{period}/{names}`). Unscoped names are fetched in one bulk request; scoped names (`@scope/name`) one request each, as the API requires. A package the API does not know is reported with null counts when several are asked, and as `not_found` when it is the only one.

### When to use

Compare popularity of a few packages or get the weekly/monthly/yearly download total of one; use `get_download_range` for a daily series.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/npm/get-downloads" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"packages": ["[]"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `packages` | array<string> | Yes | 1-128 package names. |
| `period` | string | No | `last-day`, `last-week`, `last-month`, `last-year`, a single `YYYY-MM-DD` or a `YYYY-MM-DD:YYYY-MM-DD` range (npm caps ranges at 18 months). Counts lag the current day by 1-3 days. Pattern: ^(last-day/last-week/last-month/last-year/[0-9]{4}-[0-9]{2}-[0-9]{2}(:[0-9]{4}-[0-9]{2}-[0-9]{2})?)$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "observed_at_ms": 1790282745703,
  "period": "last-week",
  "results": [
    {
      "downloads": 101489586,
      "end": "2026-09-21",
      "package": "express",
      "start": "2026-09-15"
    }
  ],
  "source_urls": [
    "https://api.npmjs.org/downloads/point/last-week/express,react"
  ]
}
```

### Notes

- Data comes from npm and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/npm/get-downloads.json`](../../../catalog/models/npm/get-downloads.json) · Store page: https://www.sandbase.ai/model/npm/get-downloads
