# Adyntel Meta Ads Library Search API: pricing, parameters and code examples

`adyntel/meta-ads-library-search` · data API · Adyntel · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.112 per call · **Modes:** sync

Search the Meta ad library by keyword and read one page.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.112)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "adyntel/meta-ads-library-search", "keyword": "running shoes"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('adyntel/meta-ads-library-search', {'keyword': 'running shoes'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("adyntel/meta-ads-library-search", {
  "keyword": "running shoes"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "adyntel/meta-ads-library-search", sandbase.Params{
	"keyword": "running shoes",
})
```

Same call via the path form: `POST /v1/api/adyntel/meta-ads-library-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | Keyword to search in the Meta ad library.  |
| `country_code` | string |  | One ISO country code, or ALL.  |
| `continuation_token` | string |  | Token from the previous page.  |

## Details

The Adyntel Meta Ads Library Search API retrieves ads from the Meta Ad Library matching a specified text keyword. It accepts search parameters including the query string, target country code, and pagination tokens. Responses contain metadata about the query and a nested list of ad records grouped by collation.

### Use cases

- Monitor competitor ad creatives and marketing messaging running across Meta platforms for specific product categories.
- Analyze call-to-action choices and destination landing pages used in active ad campaigns.
- Track which publisher platforms like Facebook or Instagram are targeted by ads in a niche.
- Extract image assets and carousel card copy associated with keyword-based advertising campaigns.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/adyntel/meta-ads-library-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "running shoes"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Keyword to search in the Meta ad library. |
| `country_code` | string | No | One ISO country code, or ALL. |
| `continuation_token` | string | No | Token from the previous page. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "active_status": "active",
  "ad_type": "all",
  "continuation_token": "AQHTLQw9nAmUMjy-7hG3FuTEOQk71Lx1t3uwEPLO5loWnUTwBlPe7hQFsUCUzr1gMnHU",
  "country_code": "ALL",
  "is_result_complete": false,
  "media_types": "all",
  "number_of_ads": 50001,
  "platform": [
    "facebook"
  ],
  "query": "running shoes",
  "results": [
    [
      {
        "ad_archive_id": "953573607005202",
        "ad_id": null,
        "archive_types": null,
        "categories": [
          "UNKNOWN"
        ],
        "collation_count": null,
        "collation_id": null,
        "contains_digital_created_media": false,
        "contains_sensitive_content": false,
        "currency": "",
        "end_date": 1797148800,
        "entity_type": null,
        "fev_info": null,
        "gated_type": "ELIGIBLE",
        "has_user_reported": false,
        "hidden_safety_data": null,
        "hide_data_status": "NONE",
        "impressions_with_index": {
          "impressions_index": -1,
          "impressions_text": null
        },
        "is_aaa_eligible": false,
        "is_active": true,
        "is_profile_page": null,
        "menu_items": [],
        "page_id": "269617286730030",
        "page_is_deleted": false,
        "page_name": "Meesho",
        "political_countries": null,
        "publisher_platform": [
          "FACEBOOK"
        ],
        "reach_estimate": null,
        "regional_regulation_data": {
          "finserv": {
            "is_deemed_finserv": false,
            "is_limited_delivery": false
          },
          "tw_anti_scam": {
            "is_limited_delivery": false
          }
        },
        "report_count": null,
        "snapshot": {
          "additional_info": null,
          "body": {
            "text": "Another reason to try Meesho? 🤩 Get up to 35% off on your first order! Also enjoy 🚚 Free Delivery 💸 Cash-on-delivery ↩️ Easy returns 💰 Instant refunds"
          },
          "branded_content": null,
          "brazil_tax_id": null,
          "byline": null,
          "caption": "meesho.com",
          "cards": [
            {
              "body": "Another reason to try Meesho? 🤩 Get up to 35% off on your first order! Also enjoy 🚚 Free Delivery 💸 Cash-on-delivery ↩️ Easy returns 💰 Instant refunds",
              "caption": "meesho.com",
              "cta_text": "Shop Now",
              "cta_type": "SHOP_NOW",
              "image_crops": [],
              "link_description": "",
              "link_url": "https://www.meesho.com/Beautiful%20Solid%20Dial%20Designer%20Metal%20Analog%20Women%20Watches%20for%20Girls/p/60GLR",
              "original_image_url": "https://scontent.fsyq9-1.fna.fbcdn.net/v/t39.35426-6/719210419_1396220725896808_2914333168443133969_n.jpg?_nc_cat=108&_nc_map=urlgen_bucketless&ccb=1-7&_nc_s...",
              "resized_image_url": "https://scontent.fsyq9-1.fna.fbcdn.net/v/t39.35426-6/719210419_1396220725896808_2914333168443133969_n.jpg?stp=dst-jpg_s600x600_tt6&_nc_cat=108&_nc_map=urlgen...",
              "title": "Beautiful Solid Dial Designer Metal Analog Women Watches for Girls",
              "video_hd_url": null,
              "video_preview_image_url": null,
              "video_sd_url": null,
              "watermarked_resized_image_url": "",
              "watermarked_video_hd_url": null,
              "watermarked_video_sd_url": null
            }
          ],
          "country_iso_code": null,
          "cta_text": "Shop now",
          "cta_type": "SHOP_NOW",
          "current_page_name": null,
          "disclaimer_label": null,
          "display_format": "DPA",
          "ec_certificates": [],
          "event": null,
          "extra_images": [],
          "extra_links": [],
          "extra_texts": [],
          "extra_videos": [],
          "images": [],
          "is_reshared": false,
          "link_description": null,
          "link_url": "http://Meesho.com/",
          "page_categories": [
            "Shopping"
          ],
          "page_entity_type": null,
          "page_id": "269617286730030",
          "page_is_deleted": false,
          "page_is_profile_page": null,
          "page_like_count": 1891584,
          "page_name": "Meesho",
          "page_profile_picture_url": "https://scontent.fsyq9-1.fna.fbcdn.net/v/t39.35426-6/720616121_999236822844645_3944833976755217805_n.jpg?stp=dst-jpg_s60x60_tt6&_nc_cat=101&_nc_map=urlgen_bu...",
          "page_profile_uri": "https://facebook.com/meeshosupply",
          "root_reshared_post": null,
          "title": "{{product.name}}",
          "videos": []
        },
        "spend": null,
        "start_date": 1788332400,
        "state_media_run_label": null,
        "targeted_or_reached_countries": [],
        "total_active_time": null
      }
    ]
  ],
  "search_type": "keyword_unordered",
  "start_max_date": "2026-12-11T08:00:00Z",
  "start_min_date": "2025-11-05T08:00:00Z"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `query` | The search term submitted in the request. |
| `number_of_ads` | Total count of ads identified matching the search parameters. |
| `continuation_token` | Opaque cursor string used to fetch the next page of search results. |
| `is_result_complete` | Boolean indicating whether the returned dataset represents the full set of results. |

### Notes

- Filter by country using an ISO two-letter country code or pass "ALL" to search globally.
- Paginate through results by passing the returned continuation_token into subsequent requests.
- When results is empty or the endpoint returns an HTTP 204 status, no credits are deducted.
- To retrieve advertisements directly associated with a specific brand instead of searching by keyword, use [adyntel/meta-ads-library-advertiser](/apis/adyntel/meta-ads-library-advertiser).
- Data comes from Adyntel and is returned as the source publishes it.

### Pricing

$0.112 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/adyntel/meta-ads-library-search.json`](../../../catalog/models/adyntel/meta-ads-library-search.json) · Store page: https://www.sandbase.ai/model/adyntel/meta-ads-library-search
