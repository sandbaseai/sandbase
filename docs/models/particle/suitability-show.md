# Particle Suitability Show API: pricing, parameters and code examples

`particle/suitability-show` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use for whether a show is safe to advertise on and in which categories it is exposed, with the evidence.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/suitability-show", "id": "the-daily"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/suitability-show', {'id': 'the-daily'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/suitability-show", {
  "id": "the-daily"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/suitability-show", sandbase.Params{
	"id": "the-daily",
})
```

Same call via the path form: `POST /v1/api/particle/suitability-show` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404.  |
| `include` | string |  | Optional sections, comma-separated: trend for the comparison against the prior assessment, history for the list of prior assessments.  |

## Details

Returns the brand-suitability assessment for a podcast show, detailing risk levels across 12 standard content categories along with supporting excerpts and methodology. It requires a show identifier such as a slug, Particle ID, or Apple collection ID, and accepts an optional parameter to include trend comparisons and historical assessments. Unanalyzed shows return a 404 status code.

### Use cases

- Verify whether a podcast meets brand-safety thresholds before approving ad buys.
- Inspect flagged transcript excerpts to understand the exact context of sensitive topic mentions.
- Evaluate a show's risk posture across specific categories like crime, weapons, or adult content.
- Audit the episode sample window and methodology used to generate a show's suitability rating.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/suitability-show" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "the-daily"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404. |
| `include` | string | No | Optional sections, comma-separated: trend for the comparison against the prior assessment, history for the list of prior assessments. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "categories": [
    {
      "code": "adult_sexual",
      "description": "Adult or sexually explicit content.",
      "evidence": [
        {
          "episode_id": "2BCjs0JMp78HMWXzzHxUp9",
          "episode_slug": "the-firestorm-over-a-rape-allegation-at-cornell",
          "episode_title": "The Firestorm Over a Rape Allegation at Cornell",
          "excerpt": "Investigative reconstruction of the alleged Cornell sexual assault: 'she says she's really too intoxicated to consent... She says she's given more drugs, she..."
        }
      ],
      "prevalence": "INCIDENTAL",
      "reasoning": "The only sexual content in the window is journalistic coverage of an alleged campus sexual assault at Cornell, reported from documents and interviews with th...",
      "risk_level": "LOW",
      "treatment": "DOCUMENTARY",
      "verdict_basis": "content"
    }
  ],
  "confidence": "HIGH",
  "episodes_analyzed": 25,
  "evaluated_at": "2026-10-20T10:05:46.435395Z",
  "methodology": "Analyzed 25 contiguous episodes (Sept 26–Oct 20, 2026) via a full segment survey across all episodes, word-for-word transcripts of seven flagged segments (Co...",
  "overall_tier": "LIMITED",
  "sample_episode_ids": [
    "6ascPD1NdxE7XIiMc7ffWH"
  ],
  "sample_window_end_at": "2026-10-20T09:45:00Z",
  "sample_window_start_at": "2026-09-26T10:00:00Z",
  "summary": "The Daily is a mainstream daily news program whose window is dominated by midterm-election coverage, the Ukraine war, and culture/business reporting, all del..."
}
```

### Response fields

| Field | Meaning |
|---|---|
| `overall_tier` | The overall brand-suitability tier assigned to the podcast, such as LIMITED. |
| `confidence` | The confidence rating of the assessment evaluation, such as HIGH. |
| `categories[].code` | The machine-readable identifier for the evaluated brand-safety category. |
| `categories[].prevalence` | The frequency of the category's subject matter within the analyzed sample window, such as INCIDENTAL or OCCASIONAL. |
| `categories[].treatment` | How the subject matter is handled contextually within the audio, such as DOCUMENTARY. |
| `categories[].evidence[].excerpt` | Direct transcript excerpt illustrating the flagged content occurrence. |
| `episodes_analyzed` | The total integer count of contiguous episodes included in the evaluation sample. |
| `sample_window_start_at` | The ISO 8601 UTC timestamp marking the beginning of the analyzed episode date range. |
| `methodology` | A text description of the sampling strategy, segment survey coverage, and transcript analysis applied. |

### Notes

- The `id` parameter accepts a Particle show ID, Apple collection ID, or show slug, but slugs must be retrieved from API responses rather than hand-constructed.
- Pass `include=trend` or `include=history` (comma-separated) to append comparative data against prior evaluations.
- If a podcast has not yet been processed through brand-suitability analysis, the endpoint returns a 404 response.
- For basic show metadata and the top-level `suitability_tier` property without granular evidence, use [particle/podcasts-show](/apis/particle/podcasts-show).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/suitability-show.json`](../../../catalog/models/particle/suitability-show.json) · Store page: https://www.sandbase.ai/model/particle/suitability-show
