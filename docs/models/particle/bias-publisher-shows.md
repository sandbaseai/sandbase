# Particle Bias Publisher Shows API: pricing, parameters and code examples

`particle/bias-publisher-shows` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use to list a network's shows by political lean, or only the ones in a bucket.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/bias-publisher-shows", "id": "iheartpodcasts"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/bias-publisher-shows', {'id': 'iheartpodcasts'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/bias-publisher-shows", {
  "id": "iheartpodcasts"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/bias-publisher-shows", sandbase.Params{
	"id": "iheartpodcasts",
})
```

Same call via the path form: `POST /v1/api/particle/bias-publisher-shows` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Publisher slug (for example iheartpodcasts, bbc-radio-4) or id, as carried on a podcast record's publisher.  |
| `bias` | string |  | Only these buckets, comma-separated to match any, for example LEFT,LEANS_LEFT.  |
| `sort` | string |  | lean_score on the -3 to +3 scale, evaluated_at by recency, or name.  |
| `limit` | number |  | Maximum records to return.  |
| `order` | string |  | Sort direction.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `political_context` | string |  | Restrict the corpus to one political framework before aggregating.  |
| `include_non_political` | string |  | Include shows rated NOT_POLITICAL. Set false for political shows only.  |

## Details

This endpoint returns a list of podcast shows owned by a specific publisher along with their latest political bias evaluations. It requires a publisher identifier or slug and accepts optional filters for political bias classifications, geographical political context, and non-political show inclusion. Results include evaluation summaries, confidence scores, and cited evidence alongside basic show metadata.

### Use cases

- List all shows produced by a podcast network filtered by a specific political lean such as LEFT or RIGHT.
- Audit a publisher's political portfolio to identify shows classified as EXTREME_RIGHT or EXTREME_LEFT.
- Retrieve transcript and web research evidence supporting the bias ratings of a network's top shows.
- Filter out non-political programming from a publisher's catalog to analyze only political commentary podcasts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/bias-publisher-shows" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "iheartpodcasts"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Publisher slug (for example iheartpodcasts, bbc-radio-4) or id, as carried on a podcast record's publisher. |
| `bias` | string | No | Only these buckets, comma-separated to match any, for example LEFT,LEANS_LEFT. |
| `political_context` | string | No | Restrict the corpus to one political framework before aggregating. |
| `include_non_political` | string | No | Include shows rated NOT_POLITICAL. Set false for political shows only. |
| `sort` | string | No | lean_score on the -3 to +3 scale, evaluated_at by recency, or name. |
| `order` | string | No | Sort direction. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "r.4gfFCT",
  "data": [
    {
      "bias": {
        "confidence": "HIGH",
        "episodes_analyzed": 15,
        "evaluated_at": "2026-10-08T02:11:55.71954Z",
        "political_context": "US",
        "reasoning": "The Jesse Kelly Show is a nationally syndicated, strongly right-wing US political commentary program (~77% political episodes). Episode content consistently ...",
        "result": "EXTREME_RIGHT",
        "sample_episode_ids": [
          "87UAcO5SQLF9Gdjx3AIN5"
        ],
        "transcript_evidence": "Episode titles and descriptions repeatedly frame Democrats as communists and criminals: \"The Democrat Party exists on foreigners, fraud and cheating\"; \"Forei...",
        "web_research_evidence": "Wikipedia describes Jesse Kelly as a right-wing conservative radio host and avowed anti-communist; Ad Fontes Media's podcast bias chart includes The Jesse Ke..."
      },
      "podcast": {
        "id": "42iRVK1Sl6l8H49nKzriPl",
        "image_url": "https://cdn.particle.pro/url/media/84de0139-919c-5a5d-ad0d-9d3b5d271355/8fc4484260e402c2bd38148a827d04b1d1cf85fb7e0c4d07a3f717fb068d98a9",
        "popularity": 0.9114855951317077,
        "slug": "the-jesse-kelly-show",
        "title": "The Jesse Kelly Show"
      }
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | An opaque pagination string used to retrieve the next page of results. |
| `has_more` | A boolean indicating whether additional records are available beyond the current response page. |
| `data[].podcast.id` | The unique alphanumeric identifier for the podcast show. |
| `data[].podcast.title` | The display title of the podcast show. |
| `data[].podcast.popularity` | A normalized popularity rating score for the show represented as a floating-point number. |
| `data[].bias.result` | The assigned political bias category, such as RIGHT or EXTREME_RIGHT. |
| `data[].bias.confidence` | The confidence level of the political bias determination, such as HIGH. |
| `data[].bias.episodes_analyzed` | The integer count of distinct podcast episodes evaluated to determine the show's bias rating. |
| `data[].bias.evaluated_at` | The ISO 8601 timestamp indicating when the bias evaluation was performed. |
| `data[].bias.sample_episode_ids` | An array of episode identifier strings sampled during the analysis. |

### Notes

- Pagination is handled using the opaque `cursor` string and `has_more` flag; subsequent requests must supply the cursor along with identical query parameters.
- Multiple bias classifications can be filtered simultaneously by passing comma-separated values (for example, `LEFT,LEANS_LEFT`) to the `bias` parameter.
- Sorting can be configured via `sort` using `lean_score` (-3 to +3 scale), `evaluated_at`, or `name`, combined with the `order` parameter set to `asc` or `desc`.
- For publisher-level aggregated lean scores instead of show breakdowns, see [particle/bias-publisher](/apis/particle/bias-publisher).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/bias-publisher-shows.json`](../../../catalog/models/particle/bias-publisher-shows.json) · Store page: https://www.sandbase.ai/model/particle/bias-publisher-shows
