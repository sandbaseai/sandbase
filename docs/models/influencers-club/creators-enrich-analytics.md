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
                "interest": [
                  {
                    "id": 190,
                    "name": "Toys, Children & Baby"
                  }
                ],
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
                {
                  "coords": {
                    "lat": 34.05223,
                    "lon": -118.24368
                  },
                  "country": {
                    "code": "US",
                    "id": 148838,
                    "name": "United States"
                  },
                  "id": 207359,
                  "name": "Los Angeles",
                  "state": {
                    "id": 165475,
                    "name": "California"
                  },
                  "weight": 0.015066
                }
              ],
              "countries": [
                {
                  "code": "US",
                  "id": 148838,
                  "name": "United States",
                  "weight": 0.204331
                }
              ],
              "states": [
                {
                  "country": {
                    "code": "US",
                    "id": 148838,
                    "name": "United States"
                  },
                  "id": 165475,
                  "name": "California",
                  "weight": 0.041902
                }
              ],
              "subdivisions": [
                {
                  "code": "US",
                  "id": 148838,
                  "items": [
                    {
                      "id": 165475,
                      "name": "California",
                      "weight": 0.041902
                    }
                  ],
                  "name": "United States"
                }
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
                "geo": {
                  "city": {
                    "coords": {
                      "lat": 34.05223,
                      "lon": -118.24368
                    },
                    "id": 207359,
                    "name": "Los Angeles"
                  },
                  "country": {
                    "code": "US",
                    "coords": {
                      "lat": 38.89511,
                      "lon": -77.03637
                    },
                    "id": 148838,
                    "name": "United States"
                  },
                  "state": {
                    "coords": {
                      "lat": 37.231633,
                      "lon": -119.664078
                    },
                    "id": 165475,
                    "name": "California"
                  },
                  "subdivision": {
                    "coords": {
                      "lat": 37.231633,
                      "lon": -119.664078
                    },
                    "id": 165475,
                    "name": "California"
                  }
                },
                "is_verified": true,
                "picture": "https://img.onsocial.ai/v2?mb0KwpL92uYofJiSjDn1%2F6peL1lBwv3s%2BUvShHERlDYW9hcI5BCEiq0C7kKRpNfsFaBB3V8YjjxF4FJn5PJQnzReXrxlSgjihNfLWkCCJ5vyHLMtjJTtI5%2Feimxi...",
                "score": 0.143416,
                "stats": [
                  {
                    "engagements": 15509,
                    "post_type": "all"
                  }
                ],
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
                "picture": "https://img.onsocial.ai/v2?mb0KwpL92uYofJiSjDn1%2F6peL1lBwv3s%2BUvShHERlDbcGiYx%2BLDMbnXUNCiki8Xn9UXSIpF1QW5%2FtnUHO5doIAeoMTl1rbX00Nu4k8w1GVbo%2BQ7MEAAfolR8...",
                "stats": [
                  {
                    "engagements": 1153795,
                    "post_type": "all"
                  }
                ],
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
                "interest": [
                  {
                    "id": 3,
                    "name": "Music"
                  }
                ],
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
                {
                  "coords": {
                    "lat": 51.500524,
                    "lon": -0.10938
                  },
                  "country": {
                    "code": "GB",
                    "id": 62149,
                    "name": "United Kingdom"
                  },
                  "id": 175342,
                  "name": "Greater London",
                  "weight": 0.015373
                }
              ],
              "countries": [
                {
                  "code": "IN",
                  "id": 304716,
                  "name": "India",
                  "weight": 0.148106
                }
              ],
              "states": [
                {
                  "country": {
                    "code": "US",
                    "id": 148838,
                    "name": "United States"
                  },
                  "id": 165475,
                  "name": "California",
                  "weight": 0.022122
                }
              ],
              "subdivisions": [
                {
                  "code": "US",
                  "id": 148838,
                  "items": [
                    {
                      "id": 165475,
                      "name": "California",
                      "weight": 0.022122
                    }
                  ],
                  "name": "United States"
                }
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
                "geo": {
                  "country": {
                    "code": "US",
                    "coords": {
                      "lat": 38.89511,
                      "lon": -77.03637
                    },
                    "id": 148838,
                    "name": "United States"
                  },
                  "state": {
                    "coords": {
                      "lat": 37.231633,
                      "lon": -119.664078
                    },
                    "id": 165475,
                    "name": "California"
                  },
                  "subdivision": {
                    "coords": {
                      "lat": 37.231633,
                      "lon": -119.664078
                    },
                    "id": 165475,
                    "name": "California"
                  }
                },
                "is_verified": true,
                "picture": "https://img.onsocial.ai/v2?mb0KwpL92uYofJiSjDn1%2F6peL1lBwv3s%2BUvShHERlDbcGiYx%2BLDMbnXUNCiki8XnRuXzzPE6Tu6LyUc5Xc4Uia9%2BOg9WugW0SrzYZFi2HOLEIqRehKhpxV%2B5...",
                "stats": [
                  {
                    "engagements": 3860,
                    "post_type": "all"
                  }
                ],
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

### Notes

- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.4 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/creators-enrich-analytics.json`](../../../catalog/models/influencers-club/creators-enrich-analytics.json) · Store page: https://www.sandbase.ai/model/influencers-club/creators-enrich-analytics
