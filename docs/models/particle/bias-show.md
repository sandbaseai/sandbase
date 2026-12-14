# Particle Bias Show API: pricing, parameters and code examples

`particle/bias-show` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use for where a show sits politically and why, with the evidence to quote.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/bias-show", "id": "the-daily"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/bias-show', {'id': 'the-daily'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/bias-show", {
  "id": "the-daily"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/bias-show", sandbase.Params{
	"id": "the-daily",
})
```

Same call via the path form: `POST /v1/api/particle/bias-show` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404.  |

## Details

The Particle Bias Show API returns the latest political bias assessment for a podcast, including its classification bucket, confidence score, qualitative reasoning, and supporting evidence. It accepts an identifier specifying the show via a verified slug, Particle ID, or Apple collection ID. If the podcast has not yet been evaluated, the endpoint returns a 404 status.

### Use cases

- Verify the political leaning of a podcast before approving it for brand advertising campaigns.
- Display detailed bias breakdowns and corroborating quotes in media analysis dashboards.
- Audit podcast transcripts and third-party media ratings used as evidence for bias classifications.
- Retrieve sample episode IDs from analyzed shows to conduct deeper episode-level text reviews.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/bias-show" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "the-daily"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "confidence": "HIGH",
  "episodes_analyzed": 15,
  "evaluated_at": "2026-10-08T09:53:56.435092Z",
  "political_context": "US",
  "reasoning": "The Daily is the New York Times' flagship daily news podcast, heavily political (~62% political episodes), featuring exclusively NYT journalists as guests. C...",
  "result": "LEANS_LEFT",
  "sample_episode_ids": [
    "tFyBqcgulDzEt7xcLxsCO"
  ],
  "transcript_evidence": "Episode descriptions and transcripts consistently use liberal-coded framing: \"In its efforts to deport as many undocumented immigrants as possible\" and frami...",
  "web_research_evidence": "AllSides rates The Daily (NYT podcast) as Lean Left and the New York Times news section as Lean Left with high confidence (confirmed by August 2020 Blind Bia..."
}
```

### Response fields

| Field | Meaning |
|---|---|
| `confidence` | Confidence rating of the bias evaluation, such as HIGH. |
| `episodes_analyzed` | Integer count of episodes examined during the bias evaluation process. |
| `evaluated_at` | ISO 8601 UTC timestamp recording when the bias analysis was performed. |
| `political_context` | Regional or national political framework applied during analysis, such as US. |
| `reasoning` | Text explanation detailing the justification and factors contributing to the bias score. |
| `result` | Categorical bias rating assigned to the show, such as LEANS_LEFT. |
| `sample_episode_ids[]` | Unique identifier string for an individual episode sampled in the analysis. |
| `transcript_evidence` | Excerpts and framing patterns extracted directly from episode transcripts. |
| `web_research_evidence` | External third-party media ratings and research used to corroborate the finding. |

### Notes

- The `id` parameter accepts a Particle ID, a numeric Apple collection ID, or a system-generated slug; manually constructed slugs return a 404.
- Requests for shows that have not yet undergone political analysis return a 404 status code.
- For basic show metadata alongside the bias bucket, use [particle/podcasts-show](/apis/particle/podcasts-show), or check publisher-level political classifications using [particle/bias-publisher](/apis/particle/bias-publisher).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/bias-show.json`](../../../catalog/models/particle/bias-show.json) · Store page: https://www.sandbase.ai/model/particle/bias-show
