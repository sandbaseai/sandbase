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

{data: rows, meta: {note}}: each value's share of the matching ads, unpaginated. Tag dimensions are multi-label, so their shares need not sum to 1.

### When to use

Use for how a market advertises: the share of hooks, personas, offers or formats across a vertical, brand or filter. Run it twice, once with min_impressions=4, to see what the winning ads over-index on.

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

### Notes

- Data comes from Upspring and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/upspring/ads-breakdown.json`](../../../catalog/models/upspring/ads-breakdown.json) · Store page: https://www.sandbase.ai/model/upspring/ads-breakdown
