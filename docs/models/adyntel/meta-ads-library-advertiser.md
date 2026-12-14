# Adyntel Meta Ads Library Advertiser API: pricing, parameters and code examples

`adyntel/meta-ads-library-advertiser` · data API · Adyntel · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.112 per call · **Modes:** sync

Read one page of Facebook and Instagram ads for a company domain or a Facebook page.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.112)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "adyntel/meta-ads-library-advertiser"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('adyntel/meta-ads-library-advertiser', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("adyntel/meta-ads-library-advertiser", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "adyntel/meta-ads-library-advertiser", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/adyntel/meta-ads-library-advertiser` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `media_type` | string |  | Creative filter: image, meme, image_and_meme, video.  |
| `country_code` | string |  | One ISO country code, or ALL. A list of countries is a separate webhook job and is not accepted here.  |
| `facebook_url` | string |  | Facebook page URL starting with https://. return this or company_domain.  |
| `active_status` | string |  | inactive or all. Omit it for active ads only.  |
| `company_domain` | string |  | Company hostname, such as nike.com. No scheme, path, or www prefix. return this or facebook_url.  |
| `continuation_token` | string |  | Token from the previous page. One page is returned per call.  |

## Details

The Adyntel Meta Ads Library Advertiser API retrieves paginated Facebook and Instagram ad creatives for a specific brand or Facebook page. Requests require either a company domain or a full Facebook page URL, with optional filters for country code, active status, and media format. Each successful response returns advertiser details, active campaign volume, and ad objects containing copy, media assets, and target URLs.

### Use cases

- Audit active Facebook and Instagram creative variants and copy for a target competitor.
- Track product catalog links and promotional discounts used across an advertiser's carousel ads.
- Archive historical ad creatives, run dates, and publisher platform distributions for specific brands.
- Monitor destination landing pages and call-to-action choices deployed by direct competitors.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/adyntel/meta-ads-library-advertiser" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_domain": "nike.com"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company_domain` | string | No | Company hostname, such as nike.com. No scheme, path, or www prefix. return this or facebook_url. |
| `facebook_url` | string | No | Facebook page URL starting with https://. return this or company_domain. |
| `country_code` | string | No | One ISO country code, or ALL. A list of countries is a separate webhook job and is not accepted here. |
| `continuation_token` | string | No | Token from the previous page. One page is returned per call. |
| `media_type` | string | No | Creative filter: image, meme, image_and_meme, video. |
| `active_status` | string | No | inactive or all. Omit it for active ads only. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "active_status": "active",
  "continuation_token": "AQHTYvFGm_e9QVnUH8eO26Lxp8fQqhWX_XQdHiFKuuKT4Hyj2ADehDEi8ratU8zwdF6f340JLyYjhVEXOf5ZR1Wsgw",
  "count_landing_pages": 65,
  "country_code": null,
  "is_result_complete": false,
  "media_types": "all",
  "number_of_ads": 4029,
  "page_id": "15087023444",
  "platform": [
    "facebook"
  ],
  "results": [
    [
      {
        "ad_archive_id": "1702938977100376",
        "categories": [
          "UNKNOWN"
        ],
        "collation_id": null,
        "end_date": 1797235200,
        "end_date_string": "2026-12-14T08:00:00.000Z",
        "entity_type": null,
        "is_active": true,
        "page_id": "15087023444",
        "page_name": "Nike",
        "publisher_platform": [
          "FACEBOOK"
        ],
        "snapshot": {
          "body": {
            "text": "Bring sports more fully into your day with the Nike App."
          },
          "caption": "itunes.apple.com",
          "cards": [
            {
              "body": "Bring sports more fully into your day with the Nike App.",
              "caption": "itunes.apple.com",
              "cta_text": "Install Now",
              "cta_type": "INSTALL_MOBILE_APP",
              "image_crops": [],
              "link_description": "₱5,039",
              "link_url": "https://www.nike.com/ph/t/cosmic-unity-3-basketball-shoes-hcwmW0/DV2757-100",
              "original_image_url": "https://scontent-vie1-1.xx.fbcdn.net/v/t39.35426-6/431644642_737508601479774_8272309847273720820_n.jpg?_nc_cat=102&_nc_map=urlgen_bucketless&ccb=1-7&_nc_sid=...",
              "resized_image_url": "https://scontent-vie1-1.xx.fbcdn.net/v/t39.35426-6/431644642_737508601479774_8272309847273720820_n.jpg?stp=dst-jpg_s600x600_tt6&_nc_cat=102&_nc_map=urlgen_bu...",
              "title": "Cosmic Unity 3 Basketball Shoes",
              "video_hd_url": null,
              "video_preview_image_url": null,
              "video_sd_url": null,
              "watermarked_resized_image_url": "",
              "watermarked_video_hd_url": null,
              "watermarked_video_sd_url": null
            }
          ],
          "cta_text": "Install now",
          "cta_type": "INSTALL_MOBILE_APP",
          "current_page_name": null,
          "display_format": "DPA",
          "extra_images": [],
          "extra_links": [],
          "extra_texts": [],
          "extra_videos": [],
          "images": [],
          "link_description": null,
          "link_url": "http://itunes.apple.com/app/id1095459556",
          "page_categories": [
            "Sportswear"
          ],
          "page_entity_type": null,
          "page_id": "15087023444",
          "page_is_profile_page": null,
          "page_like_count": 39485794,
          "page_name": "Nike",
          "page_profile_picture_url": "https://scontent-vie1-1.xx.fbcdn.net/v/t39.35426-6/431756959_712871054375981_2401799800446082357_n.jpg?stp=dst-jpg_s60x60_tt6&_nc_cat=104&_nc_map=urlgen_buck...",
          "page_profile_uri": "https://facebook.com/nike",
          "title": "{{product.name}}",
          "videos": []
        },
        "start_date": 1744009200,
        "start_date_string": "2025-04-07T07:00:00.000Z",
        "total_active_time": null,
        "url": "https://www.facebook.com/ads/library?id=1702938977100376"
      }
    ]
  ],
  "sort_data": "SORT_BY_TOTAL_IMPRESSIONS",
  "start_max_date": "2026-12-01T08:00:00Z",
  "start_min_date": "2025-04-07T07:00:00Z",
  "unique_landing_pages": [
    "https://www.nike.com/ph/t/acg-polartec-wolf-tree-mid-rise-trousers-mVbQBn/CV0615-060"
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `number_of_ads` | Total count of ads identified for the target advertiser matching the query parameters. |
| `continuation_token` | Pagination token string used in subsequent requests to retrieve the next page of ad records. |
| `is_result_complete` | Boolean indicator that is false when additional ad records remain to be fetched across pages. |

### Notes

- Provide either company_domain (without scheme or www) or facebook_url (full URL starting with https://) to identify the advertiser.
- Pagination is handled page-by-page by passing the returned continuation_token into subsequent requests until is_result_complete is true.
- Filter by geographic location using country_code with a single ISO code or ALL; multi-country lists are not supported in this endpoint.
- For keyword-based discovery across multiple advertisers instead of target page lookup, use [adyntel/meta-ads-library-search](/apis/adyntel/meta-ads-library-search).
- Data comes from Adyntel and is returned as the source publishes it.

### Pricing

$0.112 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/adyntel/meta-ads-library-advertiser.json`](../../../catalog/models/adyntel/meta-ads-library-advertiser.json) · Store page: https://www.sandbase.ai/model/adyntel/meta-ads-library-advertiser
