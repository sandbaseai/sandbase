# Upspring Ads Search API: pricing, parameters and code examples

`upspring/ads-search` · data API · Upspring · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use to find Meta ads matching a free-text idea, relevance-ranked across Upspring's competitor ad corpus, optionally in given countries.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "upspring/ads-search", "q": "prebiotic soda"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('upspring/ads-search', {'q': 'prebiotic soda'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("upspring/ads-search", {
  "q": "prebiotic soda"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "upspring/ads-search", sandbase.Params{
	"q": "prebiotic soda",
})
```

Same call via the path form: `POST /v1/api/upspring/ads-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string | yes | Free-text brief, for example prebiotic soda or greens powder daily drink. Hybrid semantic and keyword match.  |
| `limit` | number |  | Ads per page, 1 to 100. Default 25.  |
| `cursor` | string |  | meta.next_cursor from the previous page, verbatim. return the same filters with it; a cursor replayed with changed filters is refused.  |
| `funnel` | array |  | Only ads with this funnel id (OR across values). Ids from taxonomy/vertical's dimensions.  |
| `include` | string |  | media adds durable {video_url, image_url, thumbnail_url, width, height} per ad. descriptors is still accepted but returns nothing extra.  |
| `persona` | array |  | Only ads with this persona id (OR across values). Ids from taxonomy/vertical's dimensions.  |
| `category` | string |  | One category id within a vertical, from taxonomy/verticals.  |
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

{data: ads, meta: {order, note, next_cursor}}. Pass meta.next_cursor back as cursor for the next page; null on the last. With exactly one advertiser_id, meta also carries status (ready, pending: retry after meta.retry_after_seconds, or unavailable).

### When to use

Use to find Meta ads matching a free-text idea, relevance-ranked across Upspring's competitor ad corpus, optionally in given countries. Re-rank the page by strength.impressions, then open the finalists with ads/detail. For the newest or best-performing ads without a query, or to filter by language, use ads/browse.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/upspring/ads-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"q": "prebiotic soda"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `q` | string | Yes | Free-text brief, for example prebiotic soda or greens powder daily drink. Hybrid semantic and keyword match. |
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
| `limit` | number | No | Ads per page, 1 to 100. Default 25. |
| `include` | string | No | media adds durable {video_url, image_url, thumbnail_url, width, height} per ad. descriptors is still accepted but returns nothing extra. |
| `cursor` | string | No | meta.next_cursor from the previous page, verbatim. return the same filters with it; a cursor replayed with changed filters is refused. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "ad_library_url": "https://www.facebook.com/ads/library/?id=898071666514451",
      "advertiser": {
        "id": "101077004856501",
        "name": "Poppi"
      },
      "countries": [
        "US"
      ],
      "dimensions": {
        "archetype": {
          "id": "the_clean_label_proof",
          "label": "The Clean Label Proof"
        },
        "funnel": {
          "id": "awareness",
          "label": "Awareness"
        },
        "hook_archetype": {
          "id": "bold_claim",
          "label": "Bold claim"
        },
        "mechanism": {
          "id": "specificity_as_credibility",
          "label": "Specificity-as-credibility"
        },
        "persona": {
          "id": "the_better_for_you_switcher",
          "label": "The Better For You Switcher"
        },
        "positioning": {
          "id": "differentiated",
          "label": "Differentiated"
        }
      },
      "hook_text": "Soda's Back, but Better",
      "id": "c481a135e07a",
      "is_active": false,
      "media_type": "video",
      "one_line": "A graphic presents prebiotic soda.",
      "started_at": "2026-09-10T07:00:00.000Z",
      "strength": {
        "engagement": "none",
        "impressions": 5
      }
    }
  ],
  "meta": {
    "next_cursor": "eyJ2IjoxLCJ0IjoicyIsImsiOjAuMDIxODAwNjcxMjM4ODczNDg4LCJhIjoiYmM4ZDYwMmJlMjRmIiwiZiI6ImQ4YzE3MjgzZWU3YjYzM2MifQ",
    "note": "Relevance-ranked matches for \"prebiotic soda\" across the highest-signal ads.",
    "order": "relevance"
  }
}
```

### Notes

- Data comes from Upspring and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/upspring/ads-search.json`](../../../catalog/models/upspring/ads-search.json) · Store page: https://www.sandbase.ai/model/upspring/ads-search
