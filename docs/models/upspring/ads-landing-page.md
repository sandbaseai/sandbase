# Upspring Ads Landing Page API: pricing, parameters and code examples

`upspring/ads-landing-page` · data API · Upspring · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.1 per call · **Modes:** sync

Use for one landing page in full, with comparable pages from other brands.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.1)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "upspring/ads-landing-page", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('upspring/ads-landing-page', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("upspring/ads-landing-page", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "upspring/ads-landing-page", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/upspring/ads-landing-page` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | page_id from ads/landing-pages, or an ad's landing_page.id.  |
| `countries` | string |  | Comma-separated ISO country codes, for example US or US,GB: only comparison pages in those markets; the page itself always returns. Omit for every market.  |

## Details

{data: page}: the page, the ads that point at it, same-type pages from other brands and similar pages from other advertisers.

### When to use

Use for one landing page in full, with comparable pages from other brands.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/upspring/ads-landing-page" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | page_id from ads/landing-pages, or an ad's landing_page.id. |
| `countries` | string | No | Comma-separated ISO country codes, for example US or US,GB: only comparison pages in those markets; the page itself always returns. Omit for every market. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "page_id": "<page_id>",
    "advertiser": {},
    "url": "<url>",
    "title": "<title>",
    "page_type": {},
    "traffic_share": 0,
    "active_ad_count": 0,
    "screenshots": {},
    "ad_ids": [],
    "same_type_other_brands": [],
    "similar_from_other_advertisers": []
  }
}
```

### Notes

- Data comes from Upspring and is returned as the source publishes it.

### Pricing

$0.1 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/upspring/ads-landing-page.json`](../../../catalog/models/upspring/ads-landing-page.json) · Store page: https://www.sandbase.ai/model/upspring/ads-landing-page
