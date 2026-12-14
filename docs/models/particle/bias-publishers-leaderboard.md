# Particle Bias Publishers Leaderboard API: pricing, parameters and code examples

`particle/bias-publishers-leaderboard` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use for which networks lean furthest left or right, are most political, or most ideologically diverse.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/bias-publishers-leaderboard", "metric": "most_left_leaning"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/bias-publishers-leaderboard', {'metric': 'most_left_leaning'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/bias-publishers-leaderboard", {
  "metric": "most_left_leaning"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/bias-publishers-leaderboard", sandbase.Params{
	"metric": "most_left_leaning",
})
```

Same call via the path form: `POST /v1/api/particle/bias-publishers-leaderboard` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Maximum records to return.  |
| `since` | string |  | Only analyses evaluated on or after this RFC 3339 timestamp.  |
| `until` | string |  | Only analyses evaluated before this RFC 3339 timestamp.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `metric` | string | yes | most_left_leaning and most_right_leaning rank by average lean; most_political by share of political shows; most_diverse and most_monolithic by spread of lean; most_analyzed by coverage.  |
| `political_context` | string |  | Restrict the corpus to one political framework before aggregating.  |
| `min_analyzed_podcasts` | number |  | Only publishers with at least this many analysed shows.  |
| `min_political_podcasts` | number |  | Only publishers with at least this many political shows; applies to score and diversity metrics.  |

## Details

This API returns a ranked leaderboard of podcast publishers based on political bias metrics, catalog diversity, or political coverage share. Requests require a target metric such as most_left_leaning or most_political, and can optionally be filtered by political context, minimum analyzed show counts, and evaluation date ranges.

### Use cases

- Identify podcast publishers with the strongest average left- or right-leaning scores across their shows.
- Rank podcast networks by the proportion of their catalog dedicated to political coverage.
- Find publishers with high ideological diversity based on the standard deviation of their shows' lean scores.
- Screen for publishers meeting minimum catalog size thresholds within a specific national political context.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/bias-publishers-leaderboard" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"metric": "most_left_leaning"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `metric` | string | Yes | most_left_leaning and most_right_leaning rank by average lean; most_political by share of political shows; most_diverse and most_monolithic by spread of lean; most_analyzed by coverage. |
| `political_context` | string | No | Restrict the corpus to one political framework before aggregating. |
| `min_analyzed_podcasts` | number | No | Only publishers with at least this many analysed shows. |
| `min_political_podcasts` | number | No | Only publishers with at least this many political shows; applies to score and diversity metrics. |
| `since` | string | No | Only analyses evaluated on or after this RFC 3339 timestamp. |
| `until` | string | No | Only analyses evaluated before this RFC 3339 timestamp. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "r.4gfFCT",
  "data": [
    {
      "coverage": {
        "analyzed_coverage": 1,
        "analyzed_podcasts": 7,
        "total_podcasts": 7
      },
      "last_evaluated_at": "2026-11-25T10:34:45.391297Z",
      "lean": {
        "avg_score": -2,
        "dominant_bias": "LEFT",
        "stddev": 0
      },
      "political_content": {
        "podcasts": 5,
        "share": 0.7142857142857143
      },
      "publisher": {
        "id": "8dFLJCj8xNsqWgTT6yfO4",
        "name": "MSW Media",
        "slug": "msw-media"
      },
      "rank": 1
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].rank` | Numerical rank of the publisher on the leaderboard according to the selected metric. |
| `data[].publisher.name` | Display name of the podcast publisher or network. |
| `data[].publisher.id` | Unique alphanumeric identifier for the publisher. |
| `data[].lean.avg_score` | Average political lean score of the publisher's shows, where negative values reflect a left lean. |
| `data[].lean.dominant_bias` | Categorical bias label assigned to the publisher, such as LEFT. |
| `data[].lean.stddev` | Standard deviation of show lean scores, indicating the publisher's ideological spread. |
| `data[].political_content.share` | Proportion of the publisher's analyzed shows categorized as political, expressed as a decimal between 0 and 1. |
| `data[].coverage.analyzed_coverage` | Fraction of the publisher's total shows that have completed bias analysis, expressed as a float between 0 and 1. |
| `data[].last_evaluated_at` | RFC 3339 timestamp indicating when the publisher's metrics were most recently calculated. |
| `cursor` | Opaque pagination cursor string to pass into subsequent requests when has_more is true. |

### Notes

- Pagination is cursor-based; include the returned cursor value along with the original query parameters to fetch subsequent pages.
- The since and until filters accept RFC 3339 timestamp strings to restrict analyses by evaluation date.
- Detailed bias breakdowns for individual publishers can be retrieved using [particle/bias-publisher](/apis/particle/bias-publisher) and [particle/bias-publisher-shows](/apis/particle/bias-publisher-shows).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/bias-publishers-leaderboard.json`](../../../catalog/models/particle/bias-publishers-leaderboard.json) · Store page: https://www.sandbase.ai/model/particle/bias-publishers-leaderboard
