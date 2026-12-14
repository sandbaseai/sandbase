# Upspring Ads Breakdown API: pricing, parameters and code examples

`upspring/ads-breakdown` · data API · Upspring · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use for how a market advertises: the share of hooks, personas, offers or formats across a vertical, brand or filter.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "upspring/ads-breakdown", "group_by": "media_type"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('upspring/ads-breakdown', {'group_by': 'media_type'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("upspring/ads-breakdown", {
  "group_by": "media_type"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "upspring/ads-breakdown", sandbase.Params{
	"group_by": "media_type",
})
```

Same call via the path form: `POST /v1/api/upspring/ads-breakdown` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `funnel` | array |  | Only ads with this funnel id (OR across values). Ids from taxonomy/vertical's dimensions.  |
| `persona` | array |  | Only ads with this persona id (OR across values). Ids from taxonomy/vertical's dimensions.  |
| `category` | string |  | One category id within a vertical, from taxonomy/verticals.  |
| `group_by` | string | yes | Dimension to break the matching ads down by.  |
| `language` | string |  | Comma-separated languages, for example de or es,pt: only ads in those languages (the voiceover's, else the ad copy's). Supported: de, en, es, fr, it, nl, pt.  |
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

The Upspring Ads Breakdown API returns the distribution and proportional share of matching ads grouped by a specified dimension, such as format, hook archetype, or persona. It requires a target dimension in the group_by parameter and accepts various optional filters like vertical, advertiser, active status, and impression strength. The response provides an unpaginated list of categories with their calculated share of the filtered ad dataset.

### Use cases

- Compare the proportion of video ads versus static image ads running across an entire industry vertical.
- Identify which hook archetypes or positioning angles are most common within a specific advertiser's active campaigns.
- Analyze differences in creative formats between low-scale ads and high-performing ads by filtering with min_impressions.
- Examine the geographic distribution of promotional offer types across different target country markets.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/upspring/ads-breakdown" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"group_by": "media_type"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `group_by` | string | Yes | Dimension to break the matching ads down by. |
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

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "description": null,
      "id": "video",
      "label": "Video",
      "share": 0.5268378743004941
    }
  ],
  "meta": {
    "note": "Distribution across the highest performance-signal ads in the matching ads. Shares describe what's working in this scope. Ads without creative-dimension anal..."
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[]` | An array of breakdown records representing the distribution of ads across the requested dimension. |
| `data[].id` | The unique identifier or slug for the specific breakdown category, such as 'video' or 'image'. |
| `data[].label` | The human-readable display name for the breakdown category. |
| `data[].description` | An optional textual description explaining the category, which can be null. |
| `data[].share` | A floating-point number between 0 and 1 representing the proportion of matching ads that possess this dimension value. |
| `meta` | An object containing contextual metadata regarding the breakdown calculation. |
| `meta.note` | A string explaining how the performance signal and sample scope were applied to derive the shares. |

### Notes

- Results are unpaginated; for multi-label dimensions like persuasion techniques, shares reflect occurrence rates and may not sum to 1.0.
- Valid values for dimension filters and taxonomy categories can be retrieved using [upspring/taxonomy-vertical](/apis/upspring/taxonomy-vertical) or [upspring/taxonomy-verticals](/apis/upspring/taxonomy-verticals).
- Country codes must be supplied as comma-separated ISO strings (e.g., 'US,GB'), and language codes must match supported tags ('de', 'en', 'es', 'fr', 'it', 'nl', 'pt').
- The min_impressions filter accepts values from 1 to 5 to isolate delivery-strength tiers, automatically excluding ads that lack an impression indicator.
- Data comes from Upspring and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/upspring/ads-breakdown.json`](../../../catalog/models/upspring/ads-breakdown.json) · Store page: https://www.sandbase.ai/model/upspring/ads-breakdown
