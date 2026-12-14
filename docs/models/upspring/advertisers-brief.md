# Upspring Advertisers Brief API: pricing, parameters and code examples

`upspring/advertisers-brief` · data API · Upspring · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.1 per call · **Modes:** sync

Use for a brand's ad strategy at a glance: size grades, Facebook and Instagram followers, Reddit sentiment, its creative fingerprint (personas, mechanisms, hooks, media mix, funnel), hook themes and its top ads.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.1)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "upspring/advertisers-brief", "id": "101077004856501"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('upspring/advertisers-brief', {'id': '101077004856501'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("upspring/advertisers-brief", {
  "id": "101077004856501"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "upspring/advertisers-brief", sandbase.Params{
	"id": "101077004856501",
})
```

Same call via the path form: `POST /v1/api/upspring/advertisers-brief` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Advertiser id from advertisers/search, advertisers/by-domain or an ad's advertiser.id. It is the brand's Facebook page id.  |

## Details

Returns an advertiser brief detailing a brand's advertising strategy, audience profiles, creative signals, sentiment, and top ad creatives. It requires the advertiser's Facebook page ID as input. Data availability is indicated by a status field, which can be ready, pending, or unavailable.

### Use cases

- Analyze a competitor's creative breakdown across marketing funnels, hooks, personas, and media formats.
- Inspect consumer sentiment and recurring complaints or praise extracted from Reddit conversations.
- Review a brand's estimated ad spend, web traffic grades, and active ad counts by country.
- Identify dominant messaging themes, offers, and call-to-action button preferences used across active ad campaigns.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/upspring/advertisers-brief" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "101077004856501"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Advertiser id from advertisers/search, advertisers/by-domain or an ad's advertiser.id. It is the brand's Facebook page id. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "active_ads_by_country": {
      "ALL": 62,
      "CA": 14,
      "US": 58
    },
    "business_profile": {
      "audience": {
        "b2b_buyer_roles": [],
        "gender_skew": {
          "id": "women",
          "label": "Mostly women"
        },
        "life_stages": [
          {
            "id": "young_adults",
            "label": "Young adults"
          }
        ]
      },
      "brief": "Poppi is a consumer brand sold through retailers in Soft drinks. Most ads ask people to buy now. Main offers: Bundles and multipacks, Money-off discount or s...",
      "business_model": {
        "id": "consumer_brand_retail",
        "label": "Consumer brand sold via retailers"
      },
      "buyer_persona": null,
      "customer_type": {
        "id": "b2c",
        "label": "Consumers"
      },
      "likely_messaging_themes": [
        {
          "id": "fun_entertainment",
          "label": "Fun & entertainment"
        }
      ],
      "main_conversion_action": {
        "id": "purchase",
        "label": "Buy now"
      },
      "messaging_themes": [],
      "offers": [
        {
          "id": "bundle",
          "label": "Bundles and multipacks"
        }
      ],
      "price_tier": null,
      "sector": {
        "id": "food_beverage",
        "label": "Food & beverage"
      },
      "taxonomy_version": "gtm-v0.4",
      "what_they_do": "Sells prebiotic soda made with fruit juice and low sugar to consumers."
    },
    "category": {
      "id": "functional_drinks",
      "label": "Functional Drinks"
    },
    "countries": [
      "US"
    ],
    "enrichment": {
      "site_rank": {
        "bucket": 500000,
        "country": "US"
      },
      "spend": {
        "estimated": true,
        "floor": "≥ $125K/mo",
        "grade": "B"
      },
      "spend_confidence": "high",
      "spend_percentile": {
        "label": "Top 5%",
        "peer_group": "US beverages"
      },
      "traffic": {
        "estimated": true,
        "floor": "≥ 300K/mo",
        "grade": "B"
      },
      "traffic_confidence": "high",
      "traffic_percentile": null
    },
    "grades_by_country": {},
    "hook_themes": [
      {
        "description": "This theme highlights Poppi's functional benefits like low sugar, prebiotics, and gut health, positioning it as a healthier, guilt-free alternative to tradit...",
        "example_hooks": [
          "Poppi · A vibrant, single-scene product ad showcasing its prebiotic soda with low sugar and trendy flavor, leveraging a 'Love Island' collaboration."
        ],
        "name": "HEALTHY SODA ALTERNATIVE"
      }
    ],
    "id": "101077004856501",
    "keywords": {
      "buttons": [
        {
          "label": "Learn more",
          "share": 46
        }
      ],
      "how_they_sell": {
        "call_to_action": [
          {
            "share": 5,
            "term": "link in bio"
          }
        ],
        "urgency": [
          {
            "share": 7,
            "term": "limited-edition"
          }
        ]
      },
      "language": "en",
      "main": [
        {
          "share": 33,
          "term": "fizz"
        }
      ]
    },
    "landing_page_types": [
      {
        "id": "the_collection_grid",
        "label": "Collection",
        "share": 0.6284403800964355
      }
    ],
    "marketing_stack": {
      "groups": {
        "ad_pixels": [
          {
            "first_seen": "2026-10-01",
            "name": "Pinterest Conversion Tag"
          }
        ],
        "ad_platforms": [
          {
            "first_seen": "2026-10-01",
            "name": "Pinterest Conversion Tag"
          }
        ],
        "store_platform": [
          {
            "first_seen": "2026-10-01",
            "name": "Shopify"
          }
        ]
      }
    },
    "name": "Poppi",
    "reddit": {
      "fetched_at": "2026-11-26T16:25:49.692Z",
      "sentiment": "mixed",
      "sentiment_note": "While some users praise the brand as a healthy soda alternative and celebrate successful marketing collaborations, others report significant digestive distre...",
      "summary": "Poppi is viewed by many as a helpful, low-calorie alternative to traditional soda, though some consumers report severe gastrointestinal issues like bloating ...",
      "themes": [
        {
          "detail": "Users report severe stomach pain, sulfur burps, and diarrhea, with some attributing these reactions to the inulin fiber content.",
          "kind": "complaint",
          "label": "Digestive Issues"
        }
      ]
    },
    "signals": {
      "funnel": [
        {
          "id": "awareness",
          "label": "Awareness",
          "share": 0.5513513513513514
        }
      ],
      "hooks": [
        {
          "id": "bold_claim",
          "label": "Bold claim",
          "share": 0.3669064748201439
        }
      ],
      "mechanisms": [
        {
          "id": "demonstration_as_claim",
          "label": "Demonstration-as-claim",
          "share": 0.3
        }
      ],
      "media_mix": [
        {
          "id": "video",
          "label": "Video",
          "share": 0.9297297297297298
        }
      ],
      "personas": [
        {
          "id": "the_better_for_you_switcher",
          "label": "The Better-For-You Switcher",
          "share": 0.44505494505494503
        }
      ]
    },
    "social": {
      "active_ads": 62,
      "fb_followers": 26050,
      "ig_followers": 721539
    },
    "status": "ready",
    "summary": {
      "one_line": "Poppi positions itself as a functional drink brand, appealing to an aspirational_25 persona through the promise of a healthier lifestyle via prebiotic sodas.",
      "short_summary": "Poppi is a functional drinks brand specializing in prebiotic sodas, targeting an aspirational_25 demographic. Its marketing leverages Aspiration-as-promise, ..."
    },
    "top_ads": [
      {
        "id": "a6acf8dcb30b",
        "is_active": true,
        "media_type": "video",
        "one_line": "A video promotes seasonal cranberry flavored soda."
      }
    ],
    "vertical": {
      "id": "beverages",
      "label": "Beverages"
    }
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.status` | Processing status of the advertiser brief, returning 'ready', 'pending', or 'unavailable'. |
| `data.active_ads_by_country` | An object mapping ISO country codes (or 'ALL') to the count of currently active ads in those regions. |
| `data.enrichment.spend` | Estimated monthly ad spend metrics, including a letter grade and a minimum spend floor formatted as a currency string. |
| `data.reddit.themes[]` | Recurring discussion themes on Reddit, categorized by kind ('praise' or 'complaint') alongside descriptive text. |
| `data.signals.funnel[]` | Distribution of ad creatives mapped across funnel stages (e.g., awareness, consideration, conversion) with proportional decimal shares totaling 1.0. |
| `data.signals.media_mix[]` | Breakdown of ad creative formats, showing the relative decimal share for video and image formats. |
| `data.hook_themes[]` | Identified creative hook strategies containing theme names, descriptive summaries, and concrete ad examples. |
| `data.top_ads[]` | List of top performing or prominent ad records containing their unique ID, active status, media format, and a one-line summary. |
| `data.social.ig_followers` | Total follower count on the brand's Instagram profile. |

### Notes

- The input `id` must be the brand's Facebook page ID, which can be retrieved via [upspring/advertisers-search](/apis/upspring/advertisers-search) or [upspring/advertisers-by-domain](/apis/upspring/advertisers-by-domain).
- If `status` is 'pending', the brief is partial and the endpoint should be polled again after the duration indicated in `refetch_after`.
- A brief marked as 'ready' may continue to populate optional fields over time, while 'unavailable' responses return minimal advertiser metadata.
- Data comes from Upspring and is returned as the source publishes it.

### Pricing

$0.1 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/upspring/advertisers-brief.json`](../../../catalog/models/upspring/advertisers-brief.json) · Store page: https://www.sandbase.ai/model/upspring/advertisers-brief
