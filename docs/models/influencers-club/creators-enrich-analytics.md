# Influencers.club Creators Enrich Analytics API: pricing, parameters and code examples

`influencers-club/creators-enrich-analytics` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.4 per call · **Modes:** sync

Enrich by handle analytics.

## Pricing

- **$0.4 per call** (USD)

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

Complete upstream JSON response; pagination is explicit and optional fields may be absent or null.

### When to use

Enrich by handle analytics. One upstream call, 200 Firecrawl credits per call. Pagination is explicit; no automatic enrichment or follow-up calls. Reference: https://docs.influencers.club/openapi/enrich-by-handle-analytics/public_v1_creators_enrich_handle_analytics_create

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "result": {
    "tiktok": {
      "audience": {
        "audience_commenters": {
          "error": "empty_audience",
          "success": false
        },
        "audience_credibility_followers_histogram": null,
        "audience_credibility_likers_histogram": null,
        "audience_followers": {
          "data": {
            "audience_ages": [
              {
                "code": "13-17",
                "weight": 0.087768
              }
            ],
            "audience_genders": [
              {
                "code": "FEMALE",
                "weight": 0.370899
              }
            ],
            "audience_genders_per_age": [
              {
                "code": "13-17",
                "female": 0.040926,
                "male": 0.046841
              }
            ],
            "audience_geo": {
              "countries": [
                {
                  "code": "US",
                  "id": 148838,
                  "name": "United States",
                  "weight": 0.100066
                }
              ]
            },
            "audience_languages": [
              {
                "code": "en",
                "name": "English",
                "weight": 0.308491
              }
            ],
            "audience_lookalikes": [
              {
                "engagements": 1108516,
                "followers": 86900000,
                "fullname": "Zach King",
                "geo": {
                  "country": {
                    "code": "US",
                    "coords": {
                      "lat": 38.89511,
                      "lon": -77.03637
                    },
                    "id": 148838,
                    "name": "United States"
                  }
                },
                "is_verified": true,
                "picture": "https://img.onsocial.ai/v2?9gRRkBbg4nctjMDXek72QaD1Z6ujEs9fS8Aa10L%2B0D8gQQMpLWaQYL0e7nkOKdaBjMUdJVc9RKUNUgJJkyqewaG6W%2FqY%2FhwargowASb5RVU%2BegOmeJJHFQN%2F...",
                "score": 0.261151,
                "stats": [
                  {
                    "engagements": 1108516,
                    "post_type": "all"
                  }
                ],
                "url": "https://www.tiktok.com/share/user/68616495085350913",
                "user_id": "68616495085350913",
                "username": "zachking"
              }
            ],
            "audience_reachability": [
              {
                "code": "-500",
                "weight": 0.461134
              }
            ],
            "notable_users": [
              {
                "engagements": 110,
                "followers": 521100,
                "fullname": "shexo.saleh",
                "geo": {
                  "country": {
                    "code": "DE",
                    "coords": {
                      "lat": 52.52437,
                      "lon": 13.41053
                    },
                    "id": 51477,
                    "name": "Germany"
                  }
                },
                "is_verified": false,
                "picture": "https://img.onsocial.ai/v2?4e7GkPsCtkrXRAYTZgKXbafNZS%2FbrLmKITU21vToT5mzWQ%2B7IYXnWjwc3JR2GJogeTugkJ%2FmNONkmk3kv%2BZ2bh1kLcT4cWFQd3R6dsOkzy9EW1QTy%2F1oQyy6...",
                "stats": [
                  {
                    "engagements": 110,
                    "post_type": "all"
                  }
                ],
                "url": "https://www.tiktok.com/share/user/222554343773003776",
                "user_id": "222554343773003776",
                "username": "shexo.saleh"
              }
            ],
            "notable_users_ratio": 0.13729
          },
          "success": true
        },
        "audience_likers": {
          "error": "empty_audience",
          "success": false
        }
      },
      "brands_found": [
        "007"
      ],
      "challenges_list": [],
      "comment_count_avg": 19805.48,
      "comments_median": 12700,
      "creator_follower_growth": {
        "12_months_ago": 0.9100000262260436,
        "3_months_ago": 0.6700000166893005,
        "6_months_ago": 1.6699999570846558,
        "9_months_ago": 1.340000033378601
      },
      "duration_avg": 28.7,
      "has_merch": false,
      "hashtags": [
        "comedy"
      ],
      "likes_median": 1103613,
      "niche_sub_class": [
        "water sports"
      ],
      "play_count_avg": 24982785.3,
      "play_count_median": 12286502,
      "posting_frequency": 0,
      "posting_frequency_recent_months": 7,
      "promotes_affiliate_links": false,
      "reach_score": 66266644.7,
      "reach_score_list": [
        20886922
      ],
      "saves_count_list": [
        16446
      ],
      "saves_median": 45221,
      "shares_median": 20038,
      "tagged": [],
      "total_likes": 2691128175,
      "total_saves": 2393025,
      "total_shares": 1928271
    }
  }
}
```

### Notes

- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.4 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/creators-enrich-analytics.json`](../../../catalog/models/influencers-club/creators-enrich-analytics.json) · Store page: https://www.sandbase.ai/model/influencers-club/creators-enrich-analytics
