# Upspring Advertisers Search API: pricing, parameters and code examples

`upspring/advertisers-search` · data API · Upspring · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use to find a brand's advertiser id by name, website or Facebook page, or to list and rank the advertisers in a vertical, category or country: the top ad spenders in US skincare (vertical=skincare, countries=US,…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "upspring/advertisers-search"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('upspring/advertisers-search', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("upspring/advertisers-search", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "upspring/advertisers-search", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/upspring/advertisers-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `geo` | string |  | Primary geography, for example US.  |
| `name` | string |  | Fuzzy brand name, typo and accent tolerant.  |
| `sort` | string |  | Growth order: ad_change or ad_change_pct (biggest move first), first_seen (newest first) or climb (newest climb first). Omit for match strength, else ad volume.  |
| `limit` | number |  | Advertisers per page, 1 to 50. Default 25.  |
| `cursor` | string |  | meta.next_cursor from the previous page, verbatim. return the same filters with it; a cursor replayed with changed filters is refused.  |
| `domain` | string |  | Website: full URL, bare domain, name without TLD or a partial term.  |
| `fb_page` | string |  | Facebook page URL or numeric page id (exact); a vanity URL falls back to a name match.  |
| `lp_type` | string |  | Landing page type ids (comma list), for example the_quiz_landing,the_listicle_page: the advertiser's main landing page type.  |
| `min_ads` | number |  | Only advertisers with at least this many analyzed active ads.  |
| `category` | string |  | One category id within a vertical, from taxonomy/verticals.  |
| `vertical` | array |  | Vertical id(s), for example beverages or skincare. Ids come from taxonomy/verticals.  |
| `countries` | string |  | Comma-separated ISO country codes, for example US or US,GB: only advertisers with active ads in any of those markets. Omit for every market.  |
| `spend_rank` | string |  | Only advertisers ranked at least this high by estimated Meta ad spend among similar advertisers in their industry (US): top_5 keeps Top 1% and Top 5%. A rank, not a size.  |
| `spend_tier` | string |  | Only advertisers whose spend scale grade is this tier or bigger (D < C < B < A < A+). Coarse estimates, never exact figures.  |
| `ad_velocity` | string |  | Only advertisers whose active ad count is growing (or declining) over the last 60 days.  |
| `media_focus` | string |  | video and/or image (comma list): advertisers where that format is at least 60% of 5+ analyzed ads.  |
| `funnel_focus` | string |  | awareness, consideration and/or conversion (comma list): the advertiser's most common funnel stage.  |
| `traffic_rank` | string |  | Only advertisers ranked at least this high by site traffic among similar advertisers in their industry (US): top_5 keeps Top 1% and Top 5%. A rank, not a size.  |
| `traffic_tier` | string |  | Only advertisers whose traffic scale grade is this tier or bigger (D < C < B < A < A+). Coarse estimates, never exact figures.  |
| `ad_change_min` | number |  | Non-zero. Positive: added at least this many active ads over the window; negative: cut at least this many.  |
| `climbed_since` | string |  | YYYY-MM. Only brands whose website climbed the popularity buckets in this month or later.  |
| `first_seen_to` | string |  | YYYY-MM. Only brands first seen in this month or earlier.  |
| `ad_change_days` | number |  | Window for the active-ad change, 7 to 90 days.  |
| `min_active_ads` | number |  | Only advertisers running at least this many active ads now, including brands not analyzed yet. 20 is a good floor, 10 for small categories.  |
| `first_seen_from` | string |  | YYYY-MM. Only brands first seen (first showed scale signals) in this month or later.  |
| `ad_change_min_pct` | number |  | Non-zero. The same as a percentage of the start count: 100 at least doubled, -50 fell by at least half.  |

## Details

The Upspring Advertisers Search API queries and lists advertisers using filters such as name, domain, Facebook page, vertical, and country. It returns matching advertiser profiles containing active ad counts, estimated spend and traffic tiers, growth metrics, and creative strategy tags. When no specific target is searched, it defaults to ranking advertisers by relevance or active ad volume.

### Use cases

- Look up a brand's unique advertiser ID using its domain name or Facebook page URL.
- Identify the highest-spending US advertisers in a specific vertical such as skincare or apparel.
- Filter for high-growth brands that have rapidly expanded their active ad counts over the past 30 to 90 days.
- Screen for advertisers utilizing specific creative archetypes, funnels, or landing page formats.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/upspring/advertisers-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `name` | string | No | Fuzzy brand name, typo and accent tolerant. |
| `domain` | string | No | Website: full URL, bare domain, name without TLD or a partial term. |
| `fb_page` | string | No | Facebook page URL or numeric page id (exact); a vanity URL falls back to a name match. |
| `vertical` | array<string> | No | Vertical id(s), for example beverages or skincare. Ids come from taxonomy/verticals. |
| `category` | string | No | One category id within a vertical, from taxonomy/verticals. |
| `geo` | string | No | Primary geography, for example US. |
| `countries` | string | No | Comma-separated ISO country codes, for example US or US,GB: only advertisers with active ads in any of those markets. Omit for every market. |
| `min_ads` | number | No | Only advertisers with at least this many analyzed active ads. |
| `min_active_ads` | number | No | Only advertisers running at least this many active ads now, including brands not analyzed yet. 20 is a good floor, 10 for small categories. |
| `spend_tier` | string | No | Only advertisers whose spend scale grade is this tier or bigger (D < C < B < A < A+). Coarse estimates, never exact figures. |
| `traffic_tier` | string | No | Only advertisers whose traffic scale grade is this tier or bigger (D < C < B < A < A+). Coarse estimates, never exact figures. |
| `spend_rank` | string | No | Only advertisers ranked at least this high by estimated Meta ad spend among similar advertisers in their industry (US): top_5 keeps Top 1% and Top 5%. A rank, not a size. |
| `traffic_rank` | string | No | Only advertisers ranked at least this high by site traffic among similar advertisers in their industry (US): top_5 keeps Top 1% and Top 5%. A rank, not a size. |
| `ad_velocity` | string | No | Only advertisers whose active ad count is growing (or declining) over the last 60 days. |
| `media_focus` | string | No | video and/or image (comma list): advertisers where that format is at least 60% of 5+ analyzed ads. |
| `funnel_focus` | string | No | awareness, consideration and/or conversion (comma list): the advertiser's most common funnel stage. |
| `lp_type` | string | No | Landing page type ids (comma list), for example the_quiz_landing,the_listicle_page: the advertiser's main landing page type. |
| `first_seen_from` | string | No | YYYY-MM. Only brands first seen (first showed scale signals) in this month or later. |
| `first_seen_to` | string | No | YYYY-MM. Only brands first seen in this month or earlier. |
| `climbed_since` | string | No | YYYY-MM. Only brands whose website climbed the popularity buckets in this month or later. |
| `ad_change_days` | number | No | Window for the active-ad change, 7 to 90 days. |
| `ad_change_min` | number | No | Non-zero. Positive: added at least this many active ads over the window; negative: cut at least this many. |
| `ad_change_min_pct` | number | No | Non-zero. The same as a percentage of the start count: 100 at least doubled, -50 fell by at least half. |
| `sort` | string | No | Growth order: ad_change or ad_change_pct (biggest move first), first_seen (newest first) or climb (newest climb first). Omit for match strength, else ad volume. |
| `limit` | number | No | Advertisers per page, 1 to 50. Default 25. |
| `cursor` | string | No | meta.next_cursor from the previous page, verbatim. return the same filters with it; a cursor replayed with changed filters is refused. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "active_ads": 2836,
      "active_ads_by_country": {
        "ALL": 2836,
        "AR": 0,
        "AU": 1275,
        "CO": 0,
        "DE": 577,
        "ES": 576,
        "FR": 650,
        "GB": 734,
        "IT": 642,
        "MX": 764,
        "NL": 546,
        "US": 888
      },
      "category": {
        "id": "womens_clothing",
        "label": "Womens Clothing"
      },
      "countries": [
        "US"
      ],
      "domain": "meshki.com.au",
      "dominant": {
        "archetype": {
          "id": "the_lifestyle_aspiration",
          "label": "The Lifestyle Aspiration"
        },
        "mechanism": {
          "id": "aspiration_as_promise",
          "label": "Aspiration-as-promise"
        },
        "persona": {
          "id": "the_trend_chaser",
          "label": "The Trend Chaser"
        }
      },
      "enrichment": {
        "site_rank": {
          "bucket": 500000,
          "country": "US"
        },
        "spend": {
          "estimated": true,
          "floor": "≥ $400K/mo",
          "grade": "A"
        },
        "spend_confidence": "high",
        "spend_percentile": {
          "label": "Top 5%",
          "peer_group": "US apparel"
        },
        "traffic": {
          "estimated": true,
          "floor": "≥ 300K/mo",
          "grade": "B"
        },
        "traffic_confidence": "high",
        "traffic_percentile": null
      },
      "geo": "global",
      "growth": {
        "ad_change": {
          "change": -1597,
          "change_pct": -36,
          "days": 30,
          "from": 4433,
          "to": 2836
        },
        "first_seen": "2026-08",
        "popularity_climb": null
      },
      "id": "1399309633614041",
      "keywords": [
        "guest"
      ],
      "name": "Meshki",
      "subcategories": [
        {
          "id": "mini_dress",
          "label": "Mini Dress"
        }
      ],
      "vertical": {
        "id": "apparel",
        "label": "Apparel"
      }
    }
  ],
  "meta": {
    "next_cursor": "eyJ2IjoxLCJ0IjoiYiIsIm8iOjI1LCJmIjoiMzRhZmY4Y2NlOTY1NmQ1NiJ9",
    "note": "Advertisers matching your filters, ranked by ad volume. active_ads is the currently-running ad count (when known)."
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].id` | The unique numeric identifier for the advertiser. |
| `data[].name` | The commercial brand or advertiser name. |
| `data[].domain` | The primary website domain associated with the advertiser. |
| `data[].active_ads` | The total number of currently running active advertisements detected for this brand. |
| `data[].active_ads_by_country` | A key-value map showing the count of active ads running in specific ISO two-letter country codes or ALL. |
| `data[].enrichment.spend.grade` | Estimated advertising spend scale represented as a letter grade ranging from D to A+. |
| `data[].enrichment.spend_percentile.label` | The brand's spend ranking bracket relative to its peer group, such as Top 1% or Top 5%. |
| `data[].growth.ad_change.change` | The net difference in active ads added or removed across the monitored time window. |
| `data[].growth.ad_change.change_pct` | The percentage change in active ad volume across the monitored time window. |
| `meta.next_cursor` | The opaque pagination token used in the cursor parameter to fetch the next set of results. |

### Notes

- Identity parameters (name, domain, fb_page) evaluate with OR logic, whereas scope criteria like vertical and countries evaluate with AND logic.
- Pagination is controlled via limit (1 to 50, default 25) and the cursor string passed to subsequent calls.
- Vertical and category codes should align with values sourced from [upspring/taxonomy-verticals](/apis/upspring/taxonomy-verticals).
- To retrieve an advertiser's complete profile and strategy directly from a single website address, use [upspring/advertisers-by-domain](/apis/upspring/advertisers-by-domain).
- Data comes from Upspring and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/upspring/advertisers-search.json`](../../../catalog/models/upspring/advertisers-search.json) · Store page: https://www.sandbase.ai/model/upspring/advertisers-search
