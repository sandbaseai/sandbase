# Influencers.club Creators Enrich Analytics API: pricing, parameters and code examples

`influencers-club/creators-enrich-analytics` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.4 per call · **Modes:** sync

Enrich by handle analytics.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.4)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "influencers-club/creators-enrich-analytics", "handle": "nasa", "platform": "instagram"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/creators-enrich-analytics', {'handle': 'nasa', 'platform': 'instagram'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("influencers-club/creators-enrich-analytics", {
  "handle": "nasa",
  "platform": "instagram"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "influencers-club/creators-enrich-analytics", sandbase.Params{
	"handle": "nasa",
	"platform": "instagram",
})
```

Same call via the path form: `POST /v1/api/influencers-club/creators-enrich-analytics` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `handle` | string | yes | Handle.  |
| `platform` | string | yes | Platform.  |
| `include_lookalikes` | boolean |  | include lookalikes  |

## Details

The Influencers.club Creators Enrich Analytics API returns detailed audience demographics, credibility metrics, brand affinities, and lookalike creators for a given social profile. It requires a creator's handle and target platform, with an optional flag to include lookalike profiles. The response provides granular analytical breakdowns based on audience followers and engagement data.

### Use cases

- Analyze follower demographics including age, gender, ethnicity, and geographic distribution for targeted campaign planning.
- Evaluate audience credibility scores and follower distributions to detect potentially fraudulent or inflated followings.
- Discover brand affinities and niche interests to match creators with appropriate sponsorship opportunities.
- Identify lookalike creator accounts with similar audience profiles and engagement benchmarks.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/creators-enrich-analytics" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"handle": "nasa", "platform": "instagram"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `handle` | string | Yes | Handle. |
| `platform` | string | Yes | Platform. |
| `include_lookalikes` | boolean | No | include lookalikes |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "result": {
    "instagram": {
      "audience": {
        "audience_commenters": {
          "error": "empty_audience",
          "success": false
        },
        "audience_credibility_followers_histogram": [
          {
            "max": 0.567,
            "total": 8885
          }
        ],
        "audience_credibility_likers_histogram": [
          {
            "max": 0.792911,
            "total": 8542
          }
        ],
        "audience_followers": {
          "data": {
            "audience_ages": [
              {
                "code": "13-17",
                "weight": 0.045618
              }
            ],
            "audience_brand_affinity": [
              {
                "affinity": 1.344851,
                "id": 1408,
                "interest": "...",
                "name": "Walt Disney",
                "weight": 0.111947
              }
            ],
            "audience_credibility": 0.7775,
            "audience_ethnicities": [
              {
                "code": "asian",
                "name": "Asian",
                "weight": 0.174898
              }
            ],
            "audience_genders": [
              {
                "code": "FEMALE",
                "weight": 0.398572
              }
            ],
            "audience_genders_per_age": [
              {
                "code": "13-17",
                "female": 0.024257,
                "male": 0.021361
              }
            ],
            "audience_geo": {
              "cities": [
                "..."
              ],
              "countries": [
                "..."
              ],
              "states": [
                "..."
              ],
              "subdivisions": [
                "..."
              ]
            },
            "audience_interests": [
              {
                "affinity": 1.7378,
                "id": 11,
                "name": "Camera & Photography",
                "weight": 0.372029
              }
            ],
            "audience_languages": [
              {
                "code": "en",
                "name": "English",
                "weight": 0.499816
              }
            ],
            "audience_lookalikes": [
              {
                "engagements": 15509,
                "followers": 9171116,
                "fullname": "International Space Station",
                "geo": "...",
                "is_verified": true,
                "picture": "https://img.onsocial.ai/v2?mb0KwpL92uYofJiSjDn1%2F6peL1lBwv3s%2BUvShHERlDYW9hcI5BCEiq0C7kKRpNfsFaBB3V8YjjxF4FJn5PJQnzReXrxlSgjihNfLWkCCJ5vyHLMtjJTtI5%2FeimxiaTcpg%2Bxyy0iVudXYli5ANlF4vA%3D%3D",
                "score": 0.143416,
                "stats": "...",
                "url": "https://www.instagram.com/iss",
                "user_id": "953293389",
                "username": "iss"
              }
            ],
            "audience_reachability": [
              {
                "code": "-500",
                "weight": 0.5025
              }
            ],
            "audience_types": [
              {
                "code": "mass_followers",
                "weight": 0.189
              }
            ],
            "credibility_class": "bad",
            "notable_users": [
              {
                "engagements": 1153795,
                "followers": 362190689,
                "fullname": "Ariana Grande",
                "geo": "...",
                "is_verified": true,
                "picture": "https://img.onsocial.ai/v2?mb0KwpL92uYofJiSjDn1%2F6peL1lBwv3s%2BUvShHERlDbcGiYx%2BLDMbnXUNCiki8Xn9UXSIpF1QW5%2FtnUHO5doIAeoMTl1rbX00Nu4k8w1GVbo%2BQ7MEAAfolR82u3nQMSvg%2Bxyy0iVudXYli5ANlF4vA%3D%3D",
                "stats": "...",
                "url": "https://www.instagram.com/arianagrande",
                "user_id": "7719696",
                "username": "arianagrande"
              }
            ],
            "notable_users_ratio": 0.1019
          },
          "is_hidden": true,
          "success": true
        },
        "audience_likers": {
          "data": {
            "audience_accounts_created_at": [
              {
                "code": "2023-Q2",
                "weight": 0.114278
              }
            ],
            "audience_ages": [
              {
                "code": "13-17",
                "weight": 0.078415
              }
            ],
            "audience_brand_affinity": [
              {
                "affinity": 1.310916,
                "id": 138,
                "interest": "...",
                "name": "Apple",
                "weight": 0.12816
              }
            ],
            "audience_credibility": 0.90335,
            "audience_ethnicities": [
              {
                "code": "asian",
                "name": "Asian",
                "weight": 0.172103
              }
            ],
            "audience_genders": [
              {
                "code": "FEMALE",
                "weight": 0.566935
              }
            ],
            "audience_genders_per_age": [
              {
                "code": "13-17",
                "female": 0.050766,
                "male": 0.027649
              }
            ],
            "audience_geo": {
              "cities": [
                "..."
              ],
              "countries": [
                "..."
              ],
              "states": [
                "..."
              ],
              "subdivisions": [
                "..."
              ]
            },
            "audience_interests": [
              {
                "affinity": 2.089951,
                "id": 11,
                "name": "Camera & Photography",
                "weight": 0.447418
              }
            ],
            "audience_languages": [
              {
                "code": "en",
                "name": "English",
                "weight": 0.44854
              }
            ],
            "audience_reachability": [
              {
                "code": "-500",
                "weight": 0.733461
              }
            ],
            "audience_types": [
              {
                "code": "mass_followers",
                "weight": 0.060872
              }
            ],
            "credibility_class": "normal",
            "notable_users": [
              {
                "engagements": 3860,
                "followers": 103259,
                "fullname": "Bria",
                "geo": "...",
                "is_verified": true,
                "picture": "https://img.onsocial.ai/v2?mb0KwpL92uYofJiSjDn1%2F6peL1lBwv3s%2BUvShHERlDbcGiYx%2BLDMbnXUNCiki8XnRuXzzPE6Tu6LyUc5Xc4Uia9%2BOg9WugW0SrzYZFi2HOLEIqRehKhpxV%2B5lWJ%2FR0Shg%2Bxyy0iVudXYli5ANlF4vA%3D%3D",
                "stats": "...",
                "url": "https://www.instagram.com/bria.elis",
                "user_id": "1176464803",
                "username": "bria.elis"
              }
            ],
            "notable_users_ratio": 0.098211
          },
          "success": true
        }
      },
      "brand_affinity": [
        {
          "interest": [
            "Toys, Children & Baby"
          ],
          "name": "Walt Disney"
        }
      ],
      "brands_found": [
        "nasa"
      ],
      "comments_median": 1128,
      "creator_follower_growth": {
        "12_months_ago": 7.650000095367432,
        "3_months_ago": 0.009999999776482582,
        "6_months_ago": -1.0700000524520874,
        "9_months_ago": 5.829999923706055
      },
      "feed": {
        "avg_comment_count": 1936.88,
        "avg_like_count": 459009.38,
        "engagement_percent": 0.342,
        "median_comment_count": 1128,
        "median_like_count": 355753
      },
      "has_merch": false,
      "hashtags": [
        "NASA"
      ],
      "hashtags_count": [
        {
          "count": 7,
          "name": "NASA"
        }
      ],
      "income": {
        "currency": "USD",
        "max": 7113100,
        "min": 5471500
      },
      "likes_median": 317873.5,
      "posting_frequency_recent_months": 16,
      "promotes_affiliate_links": false,
      "reels": {
        "avg_comment_count": 1279.75,
        "avg_like_count": 179336,
        "avg_view_count": 4371062.75,
        "comments_count": [
          811
        ],
        "engagement_percent": 0.174,
        "last_post_date": "2026-12-12",
        "median_comment_count": 1204.5,
        "median_like_count": 179804,
        "median_view_count": 4661028.5,
        "posting_frequency": 4
      },
      "reels_percentage_last_12_posts": 33.33,
      "tagged": [
        {
          "userid": "3808579",
          "username": "nasagoddard"
        }
      ]
    }
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `result.instagram.audience.audience_followers.data.audience_credibility` | Overall follower credibility score expressed as a decimal ratio between 0 and 1. |
| `result.instagram.audience.audience_followers.data.audience_ages[].code` | Age bracket category string for the audience segment (e.g., '18-24'). |
| `result.instagram.audience.audience_followers.data.audience_ages[].weight` | Proportion of the audience falling into the specified age bracket, represented as a decimal fraction summing toward 1. |
| `result.instagram.audience.audience_followers.data.audience_genders[].code` | Audience gender classification code, such as 'MALE' or 'FEMALE'. |
| `result.instagram.audience.audience_followers.data.audience_geo.countries[].code` | Two-letter ISO country code representing the location of a follower segment. |
| `result.instagram.audience.audience_followers.data.audience_brand_affinity[].name` | Name of the commercial brand associated with audience affinity. |
| `result.instagram.audience.audience_followers.data.audience_interests[].affinity` | Relative index score measuring the audience's affinity for an interest category compared to platform baselines. |
| `result.instagram.audience.audience_credibility_followers_histogram[].total` | Count of evaluated follower accounts falling within the specific credibility score range. |

### Notes

- Requests require both 'handle' and 'platform' string fields; setting 'include_lookalikes' to true will append similar creator accounts to the audience data.
- Individual sub-metrics may return error blocks, such as 'empty_audience' with a false 'success' flag, if insufficient data exists for that metric.
- For complete profile metadata beyond audience analytics, query [influencers-club/creators-enrich-full](/apis/influencers-club/creators-enrich-full), or check [influencers-club/creators-audience-overlap](/apis/influencers-club/creators-audience-overlap) to compare shared audiences.
- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.4 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/creators-enrich-analytics.json`](../../../catalog/models/influencers-club/creators-enrich-analytics.json) · Store page: https://www.sandbase.ai/model/influencers-club/creators-enrich-analytics
