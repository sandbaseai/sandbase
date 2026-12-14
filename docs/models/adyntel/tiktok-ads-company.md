# Adyntel Tiktok Ads Company API: pricing, parameters and code examples

`adyntel/tiktok-ads-company` · data API · Adyntel · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.112 per call · **Modes:** sync

Read TikTok brand ads for a company domain.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.112)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "adyntel/tiktok-ads-company", "company_domain": "nike.com"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('adyntel/tiktok-ads-company', {'company_domain': 'nike.com'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("adyntel/tiktok-ads-company", {
  "company_domain": "nike.com"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "adyntel/tiktok-ads-company", sandbase.Params{
	"company_domain": "nike.com",
})
```

Same call via the path form: `POST /v1/api/adyntel/tiktok-ads-company` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `company_domain` | string | yes | The brand's own hostname, such as gymshark.com. tiktok.com is rejected.  |
| `influencer_ads` | boolean |  | When true, also return influencers posting sponsored content, each with a sample ad. Costs one extra credit when any ads come back.  |

## Details

This API retrieves active TikTok brand ads and profile data associated with a specific company domain. It accepts a brand's web domain and an optional flag to include sponsored influencer ads alongside the brand's own ad creatives.

### Use cases

- Analyze competitor ad creatives, captions, and music choices across TikTok campaigns.
- Monitor engagement metrics such as play counts, likes, and shares on a brand's promotional videos.
- Extract anchor tags and point-of-interest details linked inside active TikTok ad placements.
- Identify influencers publishing sponsored brand content when the influencer flag is enabled.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/adyntel/tiktok-ads-company" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_domain": "nike.com"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company_domain` | string | Yes | The brand's own hostname, such as gymshark.com. tiktok.com is rejected. |
| `influencer_ads` | boolean | No | When true, also return influencers posting sponsored content, each with a sample ad. Costs one extra credit when any ads come back. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "advertiser_data": {
    "avatar": {
      "larger": "https://p16-common-sign.tiktokcdn-us.com/tos-useast5-avt-0068-tx/e0b0ac7b6ad6447a8e923fd1eb162f2c~tplv-tiktokx-cropcenter:1080:1080.jpeg?dr=9640&refresh_toke...",
      "medium": "https://p16-common-sign.tiktokcdn-us.com/tos-useast5-avt-0068-tx/e0b0ac7b6ad6447a8e923fd1eb162f2c~tplv-tiktokx-cropcenter:720:720.jpeg?dr=9640&refresh_token=...",
      "thumb": "https://p16-common-sign.tiktokcdn-us.com/tos-useast5-avt-0068-tx/e0b0ac7b6ad6447a8e923fd1eb162f2c~tplv-tiktokx-cropcenter:100:100.jpeg?dr=9640&refresh_token=..."
    },
    "bio_link_risk": 3,
    "commerce_category": "Sports, Fitness & Outdoors",
    "commerce_user": true,
    "create_time": 1490044565,
    "created_at": "2017-03-20T21:16:05+00:00",
    "download_link_android": null,
    "download_link_ios": null,
    "follower_count": 9512603,
    "following_count": 94,
    "friend_count": 47,
    "handle_modified_at": null,
    "heart_count": 51990292,
    "id": "208464585232822272",
    "is_organization": 1,
    "language": "en",
    "nickname": "Nike",
    "nickname_modified_at": null,
    "private_account": false,
    "sec_uid": "MS4wLjABAAAA_3ndMt8d_tECTdpKgCxcx238tOnQZX-20wqN01aMui5zQ7hsqSdff-jC5qYC-Cl_",
    "secret": false,
    "signature": "Just Do It.",
    "tt_seller": false,
    "verified": true,
    "video_count": 1145
  },
  "brand_ads": [
    {
      "ad_source": 1,
      "anchors": [
        {
          "actions": [],
          "anchor_strong": null,
          "component_key": "anchor_poi",
          "description": "Location",
          "extra": {
            "Name": "Rùm",
            "category_name": "Island",
            "city_code": "11591741",
            "city_name": "Highland",
            "collect_info": "{\"poi_source\":1,\"tt_type_code\":\"08a1b0\",\"is_tt_key_category\":1,\"tt_poi_type_name_level0\":\"Travel\",\"tt_poi_type_name_level1\":\"Outdoors and Attractions\",\"is_di...",
            "fallback_address": "Rùm, Isle Of Rum PH43 4RR, UK",
            "father_poi": {
              "id": "22535796485471611",
              "keyword": "Highland",
              "scheme": "aweme://poi/detail"
            },
            "fav_cnt": 3,
            "formatted_address": "Rùm, Isle Of Rum PH43 4RR, UK",
            "is_ls_key_category": 1,
            "is_transaction_anchor": false,
            "is_tt_key_category": 1,
            "location": {
              "geohash": "gf5s247070jh",
              "lat": "57.009474",
              "lng": "-6.32387"
            },
            "poi_backend_type": "Outdoors and Attractions,Natural Landmark,Island|08a1b0",
            "poi_id": "21568226328532261",
            "poi_info_source": "google",
            "poi_mapkit_collect": false,
            "region_code": "2635167",
            "type_level": "3",
            "video_count": 75
          },
          "general_type": 1,
          "icon": {
            "height": 720,
            "uri": "tiktok-obj/fyp_Icon_Anchor-LS_POI_Location.png",
            "url_list": [
              "https://p16-common.tiktokcdn-eu.com/tiktok-obj/fyp_Icon_Anchor-LS_POI_Location.png~tplv-tiktokx-origin.image?biz_tag=anchor.poi&dr=10423&idc=no1a&ps=933b5bde..."
            ],
            "url_prefix": null,
            "width": 720
          },
          "id": "21568226328532261",
          "keyword": "Rùm",
          "log_extra": "{\"anchor_id\":\"21568226328532261\",\"anchor_name\":\"Rùm\",\"anchor_type\":\"poi\",\"collect_info\":\"{\\\"poi_source\\\":1,\\\"tt_type_code\\\":\\\"08a1b0\\\",\\\"is_tt_key_category\\\"...",
          "schema": "aweme://poi/detail?local_service_passthrough_params=%7B%22anchor_type%22%3A%22poi%22%7D",
          "thumbnail": {
            "height": 64,
            "uri": "tiktok-obj/panel_Icon_Anchor-LS_POI_Location.png",
            "url_list": [
              "https://p16-common.tiktokcdn-eu.com/tiktok-obj/panel_Icon_Anchor-LS_POI_Location.png~tplv-tiktokx-origin.image?dr=10423&t=4d5b0474&ps=933b5bde&shp=d05b14bd&s..."
            ],
            "url_prefix": null,
            "width": 64
          },
          "type": 45
        }
      ],
      "aweme_id": "7718061975636348173",
      "bc_type": 0,
      "desc": "How far would you go for good audio? For @Jauffre’s Sounds, it’s a remote Scottish island. #acg #fyp #satisfyingsounds #asmr",
      "duration": null,
      "is_ad": true,
      "music": {
        "is_commerce_music": true,
        "is_original_sound": true,
        "title": "original sound - nike"
      },
      "posted_at": 1797001351,
      "region": "GB",
      "shop_product_url": null,
      "stats": {
        "collect_count": 28,
        "comment_count": 30,
        "digg_count": 729,
        "download_count": 1,
        "play_count": 52168,
        "share_count": 15
      },
      "thumbnail_url": "https://p16-common-sign.tiktokcdn-eu.com/tos-useast5-p-0068-tx/oUQAPXQJIAWkZ9IPcxi4A3EAhEwQiBagEzkAB~tplv-tiktokx-origin.jpeg?dr=9229&refresh_token=v3_718eb9...",
      "url": "https://www.tiktok.com/@nike/video/7718061975636348173?_r=1&u_code=f0jjg35hcj3857&preview_pb=0&sharer_language=en&_d=f0ke7el0mgc65a&share_item_id=77180619756..."
    }
  ],
  "continuation_tokens": {
    "brand_ads": "1796521348789"
  },
  "handle": "nike"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `handle` | The TikTok account username associated with the company domain. |
| `advertiser_data.follower_count` | Total number of TikTok accounts following the advertiser profile. |
| `advertiser_data.commerce_category` | The business category assigned to the advertiser's commerce account. |
| `brand_ads[].aweme_id` | The unique TikTok identifier for the specific video ad. |
| `brand_ads[].desc` | The video caption text, including hashtags and user mentions. |
| `brand_ads[].posted_at` | The Unix timestamp indicating when the ad video was published. |
| `brand_ads[].region` | The ISO two-letter country code where the ad creative is served. |
| `brand_ads[].stats.play_count` | The total view count accumulated by the ad video. |
| `continuation_tokens.brand_ads` | A pagination cursor string for fetching the next page of brand ads. |

### Notes

- Pass the target brand's direct hostname (such as nike.com); tiktok.com is rejected as an input.
- When influencer_ads is set to true, the response includes an additional influencers array containing creators and sample sponsored posts.
- The API returns an HTTP 204 status code when no ad creatives are found for the provided domain.
- To analyze advertising strategies on other networks, refer to [adyntel/meta-ads-library-advertiser](/apis/adyntel/meta-ads-library-advertiser) or [adyntel/linkedin-company-ads](/apis/adyntel/linkedin-company-ads).
- Data comes from Adyntel and is returned as the source publishes it.

### Pricing

$0.112 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/adyntel/tiktok-ads-company.json`](../../../catalog/models/adyntel/tiktok-ads-company.json) · Store page: https://www.sandbase.ai/model/adyntel/tiktok-ads-company
