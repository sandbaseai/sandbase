# UN Comtrade Recent Releases API: pricing, parameters and code examples

`un-comtrade/recent-releases` · data API · UN Comtrade · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

What was published or revised in the last days, or whether a given country's new annual or monthly data has landed.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "un-comtrade/recent-releases"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('un-comtrade/recent-releases', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("un-comtrade/recent-releases", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "un-comtrade/recent-releases", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/un-comtrade/recent-releases` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `reporter_code` | string |  | Keep only releases of this UN M49 reporter code. Pattern: ^\d{1,4}$.  |

## Details

The most recent dataset releases and revisions published by UN Comtrade (GET /public/v1/getComtradeReleases), newest first as served, optionally filtered to one reporter.

### When to use

What was published or revised in the last days, or whether a given country's new annual or monthly data has landed.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/un-comtrade/recent-releases" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `reporter_code` | string | No | Keep only releases of this UN M49 reporter code. Pattern: ^\d{1,4}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 131,
  "observed_at_ms": 1797167778423,
  "releases": [
    {
      "dataset_desc": "Greece CM 202511",
      "date_release": "2026-12-12T00:00:00",
      "flag_code": "GR",
      "release_type": "revised",
      "reporter_code": 300
    }
  ],
  "source_url": "https://comtradeapi.un.org/public/v1/getComtradeReleases"
}
```

### Notes

- Data comes from UN Comtrade through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/un-comtrade/recent-releases.json`](../../../catalog/models/un-comtrade/recent-releases.json) · Store page: https://www.sandbase.ai/model/un-comtrade/recent-releases
