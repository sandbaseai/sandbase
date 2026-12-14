# Upspring Ads Detail API: pricing, parameters and code examples

`upspring/ads-detail` · data API · Upspring · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.1 per call · **Modes:** sync

Use for everything about one ad: its scored creative dimensions, hook, offer, landing page URL and product data.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.1)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "upspring/ads-detail", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('upspring/ads-detail', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("upspring/ads-detail", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "upspring/ads-detail", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/upspring/ads-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Ad id from an ads/search, ads/browse or ads/similar row.  |
| `include` | string |  | Comma-separated deep blocks: scenes (timing, description, on-screen text), transcript (timed transcript, audio and music genre), full (both), media (asset URLs).  |

## Details

{data: ad}: the scored creative dimensions, its hook, offer, landing page and store product data when the page is a product page.

### When to use

Use for everything about one ad: its scored creative dimensions, hook, offer, landing page URL and product data. Add include=full for scenes and the transcript.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/upspring/ads-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Ad id from an ads/search, ads/browse or ads/similar row. |
| `include` | string | No | Comma-separated deep blocks: scenes (timing, description, on-screen text), transcript (timed transcript, audio and music genre), full (both), media (asset URLs). |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "id": "<id>",
    "advertiser": {},
    "media_type": "<media_type>",
    "is_active": false,
    "started_at": "<started_at>",
    "one_line": "<one_line>",
    "hook_text": "<hook_text>",
    "strength": {},
    "ad_library_url": "<ad_library_url>",
    "countries": [],
    "media": {},
    "raw": false,
    "dimensions": [],
    "offer": {},
    "landing_page": {},
    "product": {}
  }
}
```

### Notes

- Data comes from Upspring and is returned as the source publishes it.

### Pricing

$0.1 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/upspring/ads-detail.json`](../../../catalog/models/upspring/ads-detail.json) · Store page: https://www.sandbase.ai/model/upspring/ads-detail
