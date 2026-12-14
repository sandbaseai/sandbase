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

This API searches a competitor ad database for Meta ads matching a free-text concept or keyword query. It returns relevance-ranked ad records containing advertiser profiles, creative hooks, one-line summaries, marketing taxonomy dimensions, and delivery strength indicators. Requests require a query string and accept optional filters for countries, verticals, advertisers, active status, and ad dimensions.

### Use cases

- Find competitor ad creatives and messaging angles matching a specific product concept or keyword.
- Identify high-performing ad variations by filtering search results using minimum impression scores.
- Analyze hook text and creative formats used across specific marketing funnel stages or buyer personas.
- Track active ads run by select competitors across specific target country markets.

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

### Response fields

| Field | Meaning |
|---|---|
| `data[].id` | Unique identifier string for the ad record. |
| `data[].ad_library_url` | Direct URL to view the ad listing in Meta's Ad Library. |
| `data[].advertiser.name` | Display name of the brand or page running the ad. |
| `data[].countries[]` | ISO country code where the ad was detected running. |
| `data[].dimensions` | Categorization object mapping the ad to taxonomy attributes such as archetype, funnel, mechanism, and persona. |
| `data[].hook_text` | Opening copy or headline extracted from the ad creative, or null if not detected. |
| `data[].is_active` | Boolean indicating whether the ad is currently running (true) or has ceased delivery (false). |
| `data[].started_at` | ISO 8601 UTC timestamp recording when the ad was first observed. |
| `data[].strength.impressions` | Integer from 1 to 5 indicating Meta delivery strength, or null if unrated. |
| `meta.next_cursor` | Opaque pagination token to pass as the cursor parameter for the next page, or null on the last page. |

### Notes

- Paginate by sending meta.next_cursor back as the cursor query parameter; the value is null when on the final page.
- When filtering by exactly one advertiser_id, meta may return a status of pending, indicating you should retry after the duration in meta.retry_after_seconds.
- Use [upspring/ads-detail](/apis/upspring/ads-detail) to fetch complete creative assets and copy for specific ad IDs found in search results.
- To browse newest or top-performing ads without a text search query, use [upspring/ads-browse](/apis/upspring/ads-browse).
- Data comes from Upspring and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/upspring/ads-search.json`](../../../catalog/models/upspring/ads-search.json) · Store page: https://www.sandbase.ai/model/upspring/ads-search
