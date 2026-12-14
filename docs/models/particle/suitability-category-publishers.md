# Particle Suitability Category Publishers API: pricing, parameters and code examples

`particle/suitability-category-publishers` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use to pivot on one category for a regulated or family brand: which networks carry the most, or least, alcohol, weapons, adult or hate-speech exposure.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/suitability-category-publishers", "code": "adult_sexual"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/suitability-category-publishers', {'code': 'adult_sexual'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/suitability-category-publishers", {
  "code": "adult_sexual"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/suitability-category-publishers", sandbase.Params{
	"code": "adult_sexual",
})
```

Same call via the path form: `POST /v1/api/particle/suitability-category-publishers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `code` | string | yes | The brand-safety category to pivot on.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `direction` | string |  | most_exposed ranks by exposure share descending; least_exposed inverts it.  |
| `treatment` | string |  | With category: only count exposure whose treatment equals this value.  |
| `min_prevalence` | string |  | With category: only count exposure at or above this prevalence. INCIDENTAL is any non-NONE prevalence.  |
| `min_analyzed_podcasts` | number |  | Exclude publishers with fewer analysed shows than this.  |

## Details

The Particle Suitability Category Publishers API returns a ranked list of podcast publishers based on their catalog exposure to a specific brand-safety category. It requires a category code and allows filtering and sorting by exposure direction, prevalence thresholds, treatment types, and minimum analyzed show counts. Each entry includes detailed prevalence and treatment metrics, overall coverage statistics, and up to three sample podcasts.

### Use cases

- Identify podcast publishers with the lowest exposure to adult or sensitive content for family-safe media buys.
- Evaluate media networks with the highest concentration of category-specific exposure for risk assessment.
- Filter out low-volume publishers by setting minimum analyzed podcast thresholds to improve data confidence.
- Analyze how specific sensitive topics are treated across a publisher's network, such as promotional versus documentary context.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/suitability-category-publishers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"code": "adult_sexual"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `code` | string | Yes | The brand-safety category to pivot on. |
| `direction` | string | No | most_exposed ranks by exposure share descending; least_exposed inverts it. |
| `min_prevalence` | string | No | With category: only count exposure at or above this prevalence. INCIDENTAL is any non-NONE prevalence. |
| `treatment` | string | No | With category: only count exposure whose treatment equals this value. |
| `min_analyzed_podcasts` | number | No | Exclude publishers with fewer analysed shows than this. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "r.4gfFCT",
  "data": [
    {
      "category_code": "adult_sexual",
      "coverage": {
        "analyzed_coverage": 0.29333333333333333,
        "analyzed_podcasts": 22,
        "quality": "LOW",
        "total_podcasts": 75
      },
      "description": "Adult or sexually explicit content.",
      "example_podcasts": [
        {
          "id": "q8ajwUMIKqerw1ej02CY5",
          "image_url": "https://podcasts-host.nyc3.digitaloceanspaces.com/en-cover/podcast-en-166-dirty-girl-audio-porn.jpg",
          "slug": "dirty-girl-audio-porn",
          "title": "Dirty Girl Audio Porn"
        }
      ],
      "exposed_count": 22,
      "exposure_share": 1,
      "high_risk_count": 22,
      "prevalence_breakdown": {
        "frequent": 0,
        "incidental": 0,
        "none": 0,
        "occasional": 0,
        "pervasive": 22
      },
      "publisher": {
        "id": "6S9qKNJfeFVZxX8ZRFbJjh",
        "name": "Audiodesires",
        "slug": "audiodesires"
      },
      "rank": 1,
      "treatment_breakdown": {
        "glamorizing": 0,
        "promotional": 22
      }
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | An opaque string token used to fetch the next page of results. |
| `has_more` | A boolean indicating whether additional records exist beyond the current page. |
| `data[].category_code` | The unique identifier string representing the evaluated brand-safety topic. |
| `data[].coverage.analyzed_coverage` | The ratio of analyzed podcasts to total podcasts for the publisher, expressed as a float between 0 and 1. |
| `data[].coverage.quality` | A quality rating string assessing the reliability of the analysis based on coverage volume. |
| `data[].exposed_count` | The absolute number of evaluated podcasts under the publisher that contain the specified category. |
| `data[].exposure_share` | The proportion of analyzed podcasts exposed to the category, expressed as a float from 0 to 1. |
| `data[].prevalence_breakdown` | An object detailing the distribution of podcast counts across exposure frequencies including incidental, occasional, frequent, and pervasive. |
| `data[].publisher.name` | The business or display name of the podcast publisher. |
| `data[].example_podcasts[].title` | The display title of an analyzed podcast demonstrating category exposure. |

### Notes

- Pagination is handled via an opaque `cursor` string; when passing the cursor to fetch the next page, ensure all other filter parameters remain unchanged.
- The `direction` parameter controls ranking order, accepting `most_exposed` for descending exposure share or `least_exposed` for ascending exposure share.
- To analyze a single publisher across all content risk categories instead of ranking by one category, use [particle/suitability-publisher](/apis/particle/suitability-publisher).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/suitability-category-publishers.json`](../../../catalog/models/particle/suitability-category-publishers.json) · Store page: https://www.sandbase.ai/model/particle/suitability-category-publishers
