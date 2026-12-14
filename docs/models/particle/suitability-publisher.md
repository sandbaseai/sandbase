# Particle Suitability Publisher API: pricing, parameters and code examples

`particle/suitability-publisher` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use for how brand-safe a network's catalogue is as a whole and where its exposure sits.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/suitability-publisher", "id": "iheartpodcasts"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/suitability-publisher', {'id': 'iheartpodcasts'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/suitability-publisher", {
  "id": "iheartpodcasts"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/suitability-publisher", sandbase.Params{
	"id": "iheartpodcasts",
})
```

Same call via the path form: `POST /v1/api/particle/suitability-publisher` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Publisher slug (for example iheartpodcasts, bbc-radio-4) or id, as carried on a podcast record's publisher.  |

## Details

This API returns aggregated brand suitability metrics across all analyzed podcasts under a specified publisher. It takes a publisher slug or unique identifier as input. The response provides safety tier distributions, risk category exposures, confidence counts, and overall catalogue coverage statistics.

### Use cases

- Assess the overall brand safety profile of a podcast network before entering catalogue-wide sponsorship agreements.
- Identify the primary content risk categories associated with a specific publisher.
- Verify the sample size and analytical coverage quality across a publisher's podcast library.
- Benchmark network suitability breakdowns against platform-wide thresholds.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/suitability-publisher" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "iheartpodcasts"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Publisher slug (for example iheartpodcasts, bbc-radio-4) or id, as carried on a podcast record's publisher. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "category_breakdown": [
    {
      "code": "adult_sexual",
      "description": "Adult or sexually explicit content.",
      "exposure_share": 0.46321525885558584,
      "frequent": 13,
      "glamorizing": 0,
      "high_risk_count": 17,
      "incidental": 87,
      "none": 197,
      "occasional": 66,
      "pervasive": 4,
      "promotional": 2
    }
  ],
  "confidence_breakdown": {
    "high": 137,
    "low": 2,
    "medium": 228
  },
  "coverage": {
    "analyzed_coverage": 0.7369477911646586,
    "analyzed_podcasts": 367,
    "quality": "HIGH",
    "total_podcasts": 498
  },
  "last_evaluated_at": "2026-12-14T13:09:38.349182Z",
  "publisher": {
    "id": "bvj125PtZl0wGlioOSGOS",
    "name": "iHeartPodcasts",
    "slug": "iheartpodcasts"
  },
  "tier_breakdown": {
    "limited": 81,
    "limited_share": 0.22070844686648503,
    "placeable_share": 0.779291553133515,
    "safe": 205,
    "safe_share": 0.55858310626703,
    "sensitive": 73,
    "sensitive_share": 0.1989100817438692,
    "unsafe": 8,
    "unsafe_share": 0.021798365122615803
  },
  "top_concerns": [
    {
      "code": "debated_social_issues",
      "description": "Debated sensitive social issues (insensitive, irresponsible, or harmful treatment).",
      "exposure_share": 0.8991825613079019,
      "high_risk_count": 97
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `coverage.analyzed_coverage` | The proportion of total podcasts analyzed for brand suitability within the publisher catalogue, expressed as a float between 0 and 1. |
| `coverage.quality` | Categorical rating indicating how representative the analyzed sample is of the publisher's catalogue (for example, 'HIGH'). |
| `tier_breakdown.safe_share` | Fraction of analyzed shows classified into the safe tier, represented as a float between 0 and 1. |
| `tier_breakdown.placeable_share` | Fraction of analyzed shows deemed eligible for ad placement, represented as a float between 0 and 1. |
| `confidence_breakdown.high` | Total count of analyzed podcasts whose suitability ratings carry a high confidence score. |
| `category_breakdown[].code` | Machine-readable identifier for the evaluated brand safety category (for example, 'adult_sexual'). |
| `category_breakdown[].exposure_share` | Fraction of analyzed shows exhibiting content related to the category, expressed as a float between 0 and 1. |
| `category_breakdown[].high_risk_count` | Total number of podcasts under this publisher flagged as high risk for the specific category. |
| `top_concerns[].code` | Machine-readable category code representing one of the publisher's most prevalent content safety risks. |
| `last_evaluated_at` | ISO 8601 UTC timestamp indicating when the publisher's suitability metrics were last calculated. |

### Notes

- The input `id` accepts either a publisher slug string (such as `iheartpodcasts`) or a publisher ID identifier.
- Data coverage varies by publisher; check `coverage.analyzed_coverage` and `coverage.quality` to ensure the sample size is representative.
- To view suitability metrics for individual shows belonging to a network, use [particle/suitability-publisher-shows](/apis/particle/suitability-publisher-shows) or [particle/suitability-show](/apis/particle/suitability-show).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/suitability-publisher.json`](../../../catalog/models/particle/suitability-publisher.json) · Store page: https://www.sandbase.ai/model/particle/suitability-publisher
