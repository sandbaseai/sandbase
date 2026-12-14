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
  -d '{"model": "upspring/ads-detail", "id": "c481a135e07a"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('upspring/ads-detail', {'id': 'c481a135e07a'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("upspring/ads-detail", {
  "id": "c481a135e07a"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "upspring/ads-detail", sandbase.Params{
	"id": "c481a135e07a",
})
```

Same call via the path form: `POST /v1/api/upspring/ads-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Ad id from an ads/search, ads/browse or ads/similar row.  |
| `include` | string |  | Comma-separated deep blocks: scenes (timing, description, on-screen text), transcript (timed transcript, audio and music genre), full (both), media (asset URLs).  |

## Details

The Upspring Ads Detail API returns comprehensive information for a single advertisement, including scored creative dimensions, hooks, promotional offers, and destination landing page metadata. It requires an ad identifier obtained from endpoints like [upspring/ads-search](/apis/upspring/ads-search). Optional parameters allow callers to include deep-dive data like timed scene descriptions, media transcripts, and asset URLs.

### Use cases

- Inspect the creative taxonomy and funnel categorization scores of a competitor's ad.
- Extract the promotional offer copy and call-to-action text used in a campaign.
- Retrieve the destination landing page URL associated with an ad creative.
- Fetch timestamps and transcript details for deeper video creative analysis by enabling optional includes.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/upspring/ads-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "c481a135e07a"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Ad id from an ads/search, ads/browse or ads/similar row. |
| `include` | string | No | Comma-separated deep blocks: scenes (timing, description, on-screen text), transcript (timed transcript, audio and music genre), full (both), media (asset URLs). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "ad_library_url": "https://www.facebook.com/ads/library/?id=898071666514451",
    "advertiser": {
      "id": "101077004856501",
      "name": "Poppi"
    },
    "countries": [
      "US"
    ],
    "dimensions": [
      {
        "field": "hook_archetype",
        "id": "bold_claim",
        "label": "Bold claim",
        "primary": true,
        "score": null
      }
    ],
    "hook_text": "Soda's Back, but Better",
    "id": "c481a135e07a",
    "is_active": false,
    "landing_page": {
      "id": "f2649b41c31d221c",
      "url": "https://www.circlek.com/store-locator"
    },
    "media_type": "video",
    "offer": {
      "cta_action": null,
      "cta_label": null,
      "text": "$279\nOffer ends 11/4/2026. Tax & deposit apply. Single at regular retail. Poppi is a registered trademark of VNGR Beverage, LLC.\nNOW AVAILABLE AT CIRCLE K",
      "type": null
    },
    "one_line": "A graphic presents prebiotic soda.",
    "product": null,
    "started_at": "2026-09-10T07:00:00.000Z",
    "strength": {
      "engagement": "none",
      "impressions": 5
    }
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.id` | The unique alphanumeric identifier of the ad. |
| `data.ad_library_url` | The direct URL to the ad entry in the Facebook Ad Library. |
| `data.advertiser.name` | The name of the brand or account running the ad. |
| `data.dimensions[].field` | The category of the creative dimension, such as 'hook_archetype' or 'funnel'. |
| `data.dimensions[].score` | The confidence or distribution score for the dimension, represented as a decimal between 0 and 1, or null. |
| `data.hook_text` | The primary opening text or hook detected in the ad creative. |
| `data.landing_page.url` | The destination URL users are directed to when clicking the ad. |
| `data.offer.text` | The detected promotional or pricing copy within the ad. |
| `data.started_at` | The ISO 8601 timestamp indicating when the ad first ran. |
| `data.strength.impressions` | A numerical indicator representing the relative volume or tier of ad impressions. |

### Notes

- The required `id` parameter is typically retrieved from [upspring/ads-search](/apis/upspring/ads-search) or [upspring/ads-similar](/apis/upspring/ads-similar).
- Pass values such as `scenes`, `transcript`, `media`, or `full` in the `include` parameter to append rich content breakdowns to the response.
- The `product` object returns null when the ad's landing page does not resolve to an identified e-commerce product page.
- Data comes from Upspring and is returned as the source publishes it.

### Pricing

$0.1 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/upspring/ads-detail.json`](../../../catalog/models/upspring/ads-detail.json) · Store page: https://www.sandbase.ai/model/upspring/ads-detail
