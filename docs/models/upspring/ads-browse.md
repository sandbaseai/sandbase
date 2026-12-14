# Upspring Ads Browse API: pricing, parameters and code examples

`upspring/ads-browse` · data API · Upspring · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use to list a brand's or a vertical's ads by filter: what an advertiser is running now (advertiser_id + is_active=true), the winners in a category (order_by=best, min_impressions=4), or the ads running in a country or…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "upspring/ads-browse"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('upspring/ads-browse', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("upspring/ads-browse", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "upspring/ads-browse", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/upspring/ads-browse` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Ads per page, 1 to 100. Default 25.  |
| `cursor` | string |  | meta.next_cursor from the previous page, verbatim. return the same filters with it; a cursor replayed with changed filters is refused.  |
| `funnel` | array |  | Only ads with this funnel id (OR across values). Ids from taxonomy/vertical's dimensions.  |
| `include` | string |  | media adds durable {video_url, image_url, thumbnail_url, width, height} per ad. descriptors is still accepted but returns nothing extra.  |
| `persona` | array |  | Only ads with this persona id (OR across values). Ids from taxonomy/vertical's dimensions.  |
| `category` | string |  | One category id within a vertical, from taxonomy/verticals.  |
| `language` | string |  | Comma-separated languages, for example de or es,pt: only ads in those languages (the voiceover's, else the ad copy's). Supported: de, en, es, fr, it, nl, pt.  |
| `order_by` | string |  | random (a fresh sample each call), recent, or best (performance-signal ranked).  |
| `vertical` | array |  | Vertical id(s), for example beverages or skincare. Ids come from taxonomy/verticals.  |
| `archetype` | array |  | Only ads with this archetype id (OR across values). Ids from taxonomy/vertical's dimensions.  |
| `countries` | string |  | Comma-separated ISO country codes, for example US or US,GB: only ads found in any of those markets, plus ads that run everywhere. Omit for every market.  |
| `is_active` | string |  | true for ads running now, false for stopped ones. Omit for both.  |
| `mechanism` | array |  | Only ads with this mechanism id (OR across values). Ids from taxonomy/vertical's dimensions.  |
| `claim_type` | array |  | Only ads that use this claim type (an ad can carry several). Ids from taxonomy/vertical's dimensions.  |
| `media_type` | array |  | Only ads with this media type id (OR across values). Ids from taxonomy/vertical's dimensions.  |
| `offer_type` | array |  | Only ads with this offer type id (OR across values). Ids from taxonomy/vertical's dimensions.  |
| `has_product` | string |  | true for ads whose landing page has store data (price, vendor), false for ads without. Omit for both.  |
| `positioning` | array |  | Only ads with this positioning id (OR across values). Ids from taxonomy/vertical's dimensions.  |
| `recency_days` | number |  | Only ads first seen in the last N days (1 to 365).  |
| `advertiser_id` | array |  | Only ads from these advertiser ids.  |
| `evidence_type` | array |  | Only ads that use this evidence type (an ad can carry several). Ids from taxonomy/vertical's dimensions.  |
| `hook_polarity` | array |  | Only ads with this hook polarity id (OR across values). Ids from taxonomy/vertical's dimensions.  |
| `hook_archetype` | array |  | Only ads with this hook archetype id (OR across values). Ids from taxonomy/vertical's dimensions.  |
| `min_impressions` | number |  | Winners-only floor on Meta's 1 to 5 delivery-strength indicator. Excludes ads without one.  |
| `persuasion_technique` | array |  | Only ads that use this persuasion technique (an ad can carry several). Ids from taxonomy/vertical's dimensions.  |

## Details

The Upspring Ads Browse API returns paginated lists of advertising creatives annotated with strategic marketing dimensions, performance signals, and status metadata. It accepts optional targeting filters including advertiser IDs, vertical categories, active status, country codes, and creative dimensions. Requests can be sorted by recency, performance rank, or randomized sampling.

### Use cases

- List all currently active ads run by a specific advertiser using advertiser_id and is_active=true.
- Find top-performing creative winners in a vertical by setting order_by=best and min_impressions=4.
- Filter creatives targeted to specific regions and languages using country codes and language tags.
- Inspect creative strategy patterns across an industry by filtering on taxonomy dimensions like funnel stage, archetype, or mechanism.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/upspring/ads-browse" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `vertical` | array<string> | No | Vertical id(s), for example beverages or skincare. Ids come from taxonomy/verticals. |
| `category` | string | No | One category id within a vertical, from taxonomy/verticals. |
| `advertiser_id` | array<string> | No | Only ads from these advertiser ids. |
| `countries` | string | No | Comma-separated ISO country codes, for example US or US,GB: only ads found in any of those markets, plus ads that run everywhere. Omit for every market. |
| `is_active` | string | No | true for ads running now, false for stopped ones. Omit for both. |
| `recency_days` | number | No | Only ads first seen in the last N days (1 to 365). |
| `has_product` | string | No | true for ads whose landing page has store data (price, vendor), false for ads without. Omit for both. |
| `min_impressions` | number | No | Winners-only floor on Meta's 1 to 5 delivery-strength indicator. Excludes ads without one. |
| `media_type` | array<string> | No | Only ads with this media type id (OR across values). Ids from taxonomy/vertical's dimensions. |
| `hook_archetype` | array<string> | No | Only ads with this hook archetype id (OR across values). Ids from taxonomy/vertical's dimensions. |
| `hook_polarity` | array<string> | No | Only ads with this hook polarity id (OR across values). Ids from taxonomy/vertical's dimensions. |
| `funnel` | array<string> | No | Only ads with this funnel id (OR across values). Ids from taxonomy/vertical's dimensions. |
| `persona` | array<string> | No | Only ads with this persona id (OR across values). Ids from taxonomy/vertical's dimensions. |
| `archetype` | array<string> | No | Only ads with this archetype id (OR across values). Ids from taxonomy/vertical's dimensions. |
| `mechanism` | array<string> | No | Only ads with this mechanism id (OR across values). Ids from taxonomy/vertical's dimensions. |
| `positioning` | array<string> | No | Only ads with this positioning id (OR across values). Ids from taxonomy/vertical's dimensions. |
| `offer_type` | array<string> | No | Only ads with this offer type id (OR across values). Ids from taxonomy/vertical's dimensions. |
| `persuasion_technique` | array<string> | No | Only ads that use this persuasion technique (an ad can carry several). Ids from taxonomy/vertical's dimensions. |
| `claim_type` | array<string> | No | Only ads that use this claim type (an ad can carry several). Ids from taxonomy/vertical's dimensions. |
| `evidence_type` | array<string> | No | Only ads that use this evidence type (an ad can carry several). Ids from taxonomy/vertical's dimensions. |
| `language` | string | No | Comma-separated languages, for example de or es,pt: only ads in those languages (the voiceover's, else the ad copy's). Supported: de, en, es, fr, it, nl, pt. |
| `order_by` | string | No | random (a fresh sample each call), recent, or best (performance-signal ranked). |
| `limit` | number | No | Ads per page, 1 to 100. Default 25. |
| `include` | string | No | media adds durable {video_url, image_url, thumbnail_url, width, height} per ad. descriptors is still accepted but returns nothing extra. |
| `cursor` | string | No | meta.next_cursor from the previous page, verbatim. return the same filters with it; a cursor replayed with changed filters is refused. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "ad_library_url": "https://www.facebook.com/ads/library/?id=1994715501915298",
      "advertiser": {
        "id": "309506851302",
        "name": "BMW USA"
      },
      "countries": [
        "US"
      ],
      "dimensions": {
        "archetype": {
          "id": "the_hero_beauty_shot",
          "label": "The Hero Beauty Shot"
        },
        "funnel": {
          "id": "awareness",
          "label": "Awareness"
        },
        "mechanism": {
          "id": "aspiration_as_promise",
          "label": "Aspiration-as-promise"
        },
        "persona": {
          "id": "the_status_seeker",
          "label": "The Status Seeker"
        },
        "positioning": {
          "id": "differentiated",
          "label": "Differentiated"
        }
      },
      "hook_text": null,
      "id": "4b12c85354c2",
      "is_active": false,
      "media_type": "image",
      "one_line": "BMW USA · hero beauty shot ad · high-status awareness campaign positioning the 4 Series Gran Coupe as an object of sculptural luxury.",
      "started_at": "2026-10-20T07:00:00.000Z",
      "strength": {
        "engagement": "none",
        "impressions": 1
      }
    }
  ],
  "meta": {
    "next_cursor": "eyJ2IjoxLCJ0IjoiYiIsIm8iOjI1LCJmIjoiNWI1ZDAzNGQ0ZDg3Y2JkMyIsInMiOiI0ODJjZGU4ZDNkOGJjNGMzIn0",
    "note": "The ads worth learning from for this scope — the highest performance-signal creative from our analysis. Results are served in a shuffled order — follow the r...",
    "order": "random"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].id` | Unique alphanumeric identifier for the ad. |
| `data[].advertiser.id` | Identifier string of the advertiser account running the ad. |
| `data[].ad_library_url` | Direct URL to the ad's entry in the Meta Ad Library. |
| `data[].is_active` | Boolean indicating whether the ad is currently running (true) or stopped (false). |
| `data[].started_at` | ISO 8601 timestamp representing when the ad was first observed running. |
| `data[].strength.impressions` | Delivery strength score on a scale from 1 to 5, or null if unrated. |
| `data[].dimensions.archetype.id` | Categorical identifier representing the structural creative format of the ad. |
| `data[].one_line` | A brief summary describing the ad creative, positioning, and strategy. |
| `meta.next_cursor` | Pagination token to provide in the cursor parameter for the next page, or null on the last page. |

### Notes

- Pagination is cursor-based: pass `meta.next_cursor` back as the `cursor` query parameter on subsequent calls until it returns null.
- When filtering by exactly one `advertiser_id`, `meta` includes a `status` field (`ready`, `pending`, or `unavailable`); if `pending`, wait for the duration specified in `meta.retry_after_seconds` before retrying.
- Valid values for dimension filters such as `vertical`, `funnel`, and `archetype` can be fetched from [upspring/taxonomy-verticals](/apis/upspring/taxonomy-verticals) and [upspring/taxonomy-vertical](/apis/upspring/taxonomy-vertical).
- Data comes from Upspring and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/upspring/ads-browse.json`](../../../catalog/models/upspring/ads-browse.json) · Store page: https://www.sandbase.ai/model/upspring/ads-browse
