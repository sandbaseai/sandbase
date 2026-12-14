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
  -d '{"model": "upspring/ads-landing-page", "id": "d2aa11f0e3baccbb"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('upspring/ads-landing-page', {'id': 'd2aa11f0e3baccbb'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("upspring/ads-landing-page", {
  "id": "d2aa11f0e3baccbb"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "upspring/ads-landing-page", sandbase.Params{
	"id": "d2aa11f0e3baccbb",
})
```

Same call via the path form: `POST /v1/api/upspring/ads-landing-page` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | page_id from ads/landing-pages, or an ad's landing_page.id.  |
| `countries` | string |  | Comma-separated ISO country codes, for example US or US,GB: only comparison pages in those markets; the page itself always returns. Omit for every market.  |

## Details

The Upspring Ads Landing Page API retrieves detailed metadata, screenshots, and associated ad IDs for a specific advertising landing page. It requires a landing page ID and accepts an optional list of country codes to filter comparative pages. The response includes the page details along with comparable landing pages of the same type or from competing advertisers.

### Use cases

- Audit the complete visual design and ad copy destination for an individual competitor's landing page.
- Identify which active ads are driving traffic to a specific destination URL.
- Compare desktop and mobile landing page layouts across multiple advertisers within the same industry vertical.
- Benchmark an advertiser's traffic share and landing page classification against comparable pages in target countries.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/upspring/ads-landing-page" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "d2aa11f0e3baccbb"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | page_id from ads/landing-pages, or an ad's landing_page.id. |
| `countries` | string | No | Comma-separated ISO country codes, for example US or US,GB: only comparison pages in those markets; the page itself always returns. Omit for every market. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "active_ad_count": 427,
    "ad_ids": [
      "049ad8e19e79"
    ],
    "advertiser": {
      "advertiser_id": "335963307560",
      "logo_url": "https://storage.googleapis.com/the-core-assets/the-core/brand/335963307560/profile.jpg",
      "name": "AliExpress",
      "vertical": "marketplace",
      "vertical_label": "Marketplace"
    },
    "captured_at": "2026-11-05T14:59:40.960Z",
    "destination_type": null,
    "display_url": "aliexpress.com",
    "fetched_at": "2026-11-05T14:58:54.120Z",
    "is_active": true,
    "page_id": "d2aa11f0e3baccbb",
    "page_type": {
      "id": "the_homepage",
      "label": "Homepage"
    },
    "same_type_other_brands": [
      {
        "active_ad_count": 1,
        "advertiser": {
          "advertiser_id": "102252608085918",
          "logo_url": null,
          "name": "Loja Uiclap",
          "vertical": "marketplace",
          "vertical_label": "Marketplace"
        },
        "captured_at": "2026-11-23T09:44:56.341Z",
        "destination_type": null,
        "display_url": "loja.uiclap.com",
        "fetched_at": "2026-11-23T09:44:39.553Z",
        "is_active": true,
        "page_id": "2c95778256c555fd",
        "page_type": {
          "id": "the_homepage",
          "label": "Homepage"
        },
        "screenshots": {
          "desktop": {
            "full_url": "https://storage.googleapis.com/the-core-assets/the-core/lps/393aedf1f4a2/clean-desktop-full.jpg",
            "preview_url": "https://storage.googleapis.com/the-core-assets/the-core/lps/393aedf1f4a2/clean-desktop-preview.jpg"
          },
          "mobile": {
            "full_url": "https://storage.googleapis.com/the-core-assets/the-core/lps/393aedf1f4a2/mobile-full.jpg",
            "preview_url": "https://storage.googleapis.com/the-core-assets/the-core/lps/393aedf1f4a2/mobile-preview.jpg"
          }
        },
        "title": "Home 🕮 Loja UICLAP",
        "traffic_share": 1,
        "url": "http://loja.uiclap.com/"
      }
    ],
    "screenshots": {
      "desktop": {
        "full_url": "https://storage.googleapis.com/the-core-assets/the-core/lps/335933c18bd5/clean-desktop-full.jpg",
        "preview_url": "https://storage.googleapis.com/the-core-assets/the-core/lps/335933c18bd5/clean-desktop-preview.jpg"
      },
      "mobile": {
        "full_url": "https://storage.googleapis.com/the-core-assets/the-core/lps/335933c18bd5/mobile-full.jpg",
        "preview_url": "https://storage.googleapis.com/the-core-assets/the-core/lps/335933c18bd5/mobile-preview.jpg"
      }
    },
    "similar_from_other_advertisers": [
      {
        "active_ad_count": 1,
        "advertiser": {
          "advertiser_id": "102252608085918",
          "logo_url": null,
          "name": "Loja Uiclap",
          "vertical": "marketplace",
          "vertical_label": "Marketplace"
        },
        "captured_at": "2026-11-23T09:44:56.341Z",
        "destination_type": null,
        "display_url": "loja.uiclap.com",
        "fetched_at": "2026-11-23T09:44:39.553Z",
        "is_active": true,
        "match": "same_industry_same_type",
        "page_id": "2c95778256c555fd",
        "page_type": {
          "id": "the_homepage",
          "label": "Homepage"
        },
        "screenshots": {
          "desktop": {
            "full_url": "https://storage.googleapis.com/the-core-assets/the-core/lps/393aedf1f4a2/clean-desktop-full.jpg",
            "preview_url": "https://storage.googleapis.com/the-core-assets/the-core/lps/393aedf1f4a2/clean-desktop-preview.jpg"
          },
          "mobile": {
            "full_url": "https://storage.googleapis.com/the-core-assets/the-core/lps/393aedf1f4a2/mobile-full.jpg",
            "preview_url": "https://storage.googleapis.com/the-core-assets/the-core/lps/393aedf1f4a2/mobile-preview.jpg"
          }
        },
        "title": "Home 🕮 Loja UICLAP",
        "traffic_share": 1,
        "url": "http://loja.uiclap.com/"
      }
    ],
    "title": "AliExpress - Affordable Chinese Stores & Free Shipping - Online Shopping",
    "traffic_share": 0.5030457,
    "url": "http://www.aliexpress.com/"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.page_id` | Unique identifier of the analyzed landing page. |
| `data.active_ad_count` | Total count of active advertisements currently directing traffic to this landing page. |
| `data.ad_ids[]` | Identifier string for an ad that directs traffic to this page. |
| `data.advertiser.name` | Brand or entity name associated with the landing page. |
| `data.page_type.id` | Classification key denoting the layout or function of the page, such as homepage. |
| `data.traffic_share` | Proportion of the advertiser's total ad-driven traffic received by this landing page, expressed as a decimal. |
| `data.screenshots.desktop.full_url` | URL pointing to the full-length desktop capture image of the landing page. |
| `data.same_type_other_brands[].page_id` | Landing page ID for a page of the same category operated by a different brand. |
| `data.similar_from_other_advertisers[].match` | Criterion defining the similarity between this competitor's page and the queried page. |

### Notes

- The required `id` parameter corresponds to a `page_id` obtained from [upspring/ads-landing-pages](/apis/upspring/ads-landing-pages) or an ad's `landing_page.id` from [upspring/ads-detail](/apis/upspring/ads-detail).
- The `countries` parameter accepts a comma-separated list of ISO country codes (such as `US` or `US,GB`) to restrict comparison pages to specific regions without affecting the main page output.
- Timestamp fields such as `captured_at` and `fetched_at` are provided in ISO 8601 UTC format.
- Data comes from Upspring and is returned as the source publishes it.

### Pricing

$0.1 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/upspring/ads-landing-page.json`](../../../catalog/models/upspring/ads-landing-page.json) · Store page: https://www.sandbase.ai/model/upspring/ads-landing-page
