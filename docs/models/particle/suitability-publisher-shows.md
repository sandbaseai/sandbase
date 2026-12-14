# Particle Suitability Publisher Shows API: pricing, parameters and code examples

`particle/suitability-publisher-shows` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use to build an inclusion or exclusion list inside one network: its shows by tier, or the ones exposed in a category.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/suitability-publisher-shows", "id": "iheartpodcasts"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/suitability-publisher-shows', {'id': 'iheartpodcasts'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/suitability-publisher-shows", {
  "id": "iheartpodcasts"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/suitability-publisher-shows", sandbase.Params{
	"id": "iheartpodcasts",
})
```

Same call via the path form: `POST /v1/api/particle/suitability-publisher-shows` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Publisher slug (for example iheartpodcasts, bbc-radio-4) or id, as carried on a podcast record's publisher.  |
| `sort` | string |  | risk_desc puts the riskiest first, risk_asc the safest, recently_evaluated the newest assessment.  |
| `tier` | string |  | Only these tiers, comma-separated to match any, for example UNSAFE,SENSITIVE.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `category` | string |  | Only shows exposed in this category.  |
| `treatment` | string |  | With category: only count exposure whose treatment equals this value.  |
| `min_prevalence` | string |  | With category: only count exposure at or above this prevalence. INCIDENTAL is any non-NONE prevalence.  |

## Details

Returns brand safety and content suitability assessments for shows associated with a specific podcast publisher. It requires a publisher slug or ID, with optional filters for risk tier, flagged categories, minimum prevalence, and treatment. Each record includes the show's overall suitability tier, assessment confidence, and categorized risk flags.

### Use cases

- Compile inclusion and exclusion show lists for advertising campaigns on a specific podcast network.
- Filter a publisher's catalog to identify shows flagged for specific topics like adult content or violence.
- Audit a publisher's inventory by sorting shows from highest to lowest suitability risk.
- Identify podcast shows that meet safety criteria at or below a specified prevalence threshold.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/suitability-publisher-shows" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "iheartpodcasts"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Publisher slug (for example iheartpodcasts, bbc-radio-4) or id, as carried on a podcast record's publisher. |
| `tier` | string | No | Only these tiers, comma-separated to match any, for example UNSAFE,SENSITIVE. |
| `category` | string | No | Only shows exposed in this category. |
| `min_prevalence` | string | No | With category: only count exposure at or above this prevalence. INCIDENTAL is any non-NONE prevalence. |
| `treatment` | string | No | With category: only count exposure whose treatment equals this value. |
| `sort` | string | No | risk_desc puts the riskiest first, risk_asc the safest, recently_evaluated the newest assessment. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "r.4gfFCT",
  "data": [
    {
      "confidence": "MEDIUM",
      "evaluated_at": "2026-08-12T18:11:01.531934Z",
      "flagged_categories": [
        {
          "code": "adult_sexual",
          "prevalence": "OCCASIONAL",
          "risk_level": "LOW",
          "treatment": "DOCUMENTARY"
        }
      ],
      "overall_tier": "UNSAFE",
      "podcast": {
        "id": "CIoXDjzen7pBmp9HXIZnC",
        "image_url": "https://play.cdnstream1.com/zjb/image/download/c8/8e/73/c88e739f-4fac-41c9-bf54-64f164bb340b_1400.jpg",
        "slug": "hot-mics",
        "title": "Hot Mics with Billy Bush"
      }
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | Opaque string token used to retrieve the next page of results. |
| `has_more` | Boolean indicating whether additional records are available after the current page. |
| `data[].confidence` | Confidence level of the suitability assessment, such as MEDIUM or HIGH. |
| `data[].evaluated_at` | ISO 8601 timestamp indicating when the show was evaluated. |
| `data[].overall_tier` | Assigned overall brand suitability tier for the show, such as UNSAFE. |
| `data[].flagged_categories[].code` | Identifier for the specific flagged content category, such as adult_sexual or crime_harmful_acts. |
| `data[].flagged_categories[].prevalence` | Frequency or extent of the flagged content, such as INCIDENTAL, OCCASIONAL, FREQUENT, or PERVASIVE. |
| `data[].flagged_categories[].risk_level` | Evaluated risk severity for the category, such as LOW, MEDIUM, or FLOOR. |
| `data[].flagged_categories[].treatment` | Contextual framing of the flagged content, such as DOCUMENTARY, EDITORIAL, or PROMOTIONAL. |
| `data[].podcast.id` | Unique alphanumeric identifier for the podcast show. |

### Notes

- Paginate through results by passing the opaque string from `cursor` into subsequent requests alongside the original filter parameters.
- The `tier` parameter accepts a comma-separated list to filter by multiple tiers (for example, `UNSAFE,SENSITIVE`).
- Results can be ordered using `sort` with `risk_desc`, `risk_asc`, or `recently_evaluated`.
- For granular episode-level context or per-category explanations for a specific show, use [particle/suitability-show](/apis/particle/suitability-show).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/suitability-publisher-shows.json`](../../../catalog/models/particle/suitability-publisher-shows.json) · Store page: https://www.sandbase.ai/model/particle/suitability-publisher-shows
