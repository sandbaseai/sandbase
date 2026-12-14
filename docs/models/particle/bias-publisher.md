# Particle Bias Publisher API: pricing, parameters and code examples

`particle/bias-publisher` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use for a network's political profile as a whole: how political its catalogue is and which way it leans.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/bias-publisher", "id": "iheartpodcasts"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/bias-publisher', {'id': 'iheartpodcasts'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/bias-publisher", {
  "id": "iheartpodcasts"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/bias-publisher", sandbase.Params{
	"id": "iheartpodcasts",
})
```

Same call via the path form: `POST /v1/api/particle/bias-publisher` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Publisher slug (for example iheartpodcasts, bbc-radio-4) or id, as carried on a podcast record's publisher.  |

## Details

The Particle Bias Publisher API returns aggregate political bias and content metrics across a podcast publisher's analyzed catalog. It requires a publisher identifier or URL slug to retrieve lean scores, political coverage ratios, and show distributions. Use this endpoint to evaluate the overarching political alignment and topic density of an audio network.

### Use cases

- Assess whether an entire podcast network aligns with brand safety and political neutrality guidelines.
- Compare the overall political lean and diversity across competing podcast networks.
- Quantify the proportion of political versus non-political content across a publisher's active shows.
- Identify dominant political affiliations within specific regional contexts for media planning.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/bias-publisher" \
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
  "coverage": {
    "analyzed_coverage": 0.7369477911646586,
    "analyzed_podcasts": 367,
    "total_podcasts": 498
  },
  "distributions": {
    "bias": [
      {
        "count": 311,
        "result": "NOT_POLITICAL"
      }
    ],
    "region": [
      {
        "count": 311,
        "political_context": "UNKNOWN"
      }
    ]
  },
  "last_evaluated_at": "2026-12-13T21:13:12.913708Z",
  "lean": {
    "avg_score": -0.07142857142857142,
    "dominant_bias": "LEANS_LEFT",
    "stddev": 1.570838141735955
  },
  "political_content": {
    "avg_topic_percentage": 0.3158986568282432,
    "podcasts": 56,
    "share": 0.15258855585831063
  },
  "publisher": {
    "id": "bvj125PtZl0wGlioOSGOS",
    "name": "iHeartPodcasts",
    "slug": "iheartpodcasts"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `coverage.analyzed_coverage` | The proportion of total network podcasts that have been evaluated for political bias, represented as a float between 0.0 and 1.0. |
| `coverage.analyzed_podcasts` | The total integer count of podcasts in the publisher's catalog that have been analyzed. |
| `distributions.bias[].result` | The bias classification category assigned to analyzed shows, such as NOT_POLITICAL, LEANS_LEFT, or RIGHT. |
| `distributions.region[].political_context` | The regional framework used for evaluating political content, such as US or UNKNOWN. |
| `lean.avg_score` | The catalog-wide mean political lean scored on a scale from -3 (far left) to +3 (far right). |
| `lean.dominant_bias` | The primary categorical bias classification for the publisher based on aggregated show scores. |
| `lean.stddev` | The standard deviation of political lean scores across shows, representing ideological diversity. |
| `political_content.share` | The fraction of analyzed podcasts within the network that feature political content, expressed as a float from 0.0 to 1.0. |
| `last_evaluated_at` | The ISO 8601 UTC timestamp recording when the publisher bias metrics were last computed. |

### Notes

- The id parameter accepts either an internal publisher ID string or a URL slug (e.g., 'iheartpodcasts').
- To retrieve individual show bias ratings that comprise this aggregate data, use [particle/bias-publisher-shows](/apis/particle/bias-publisher-shows) or [particle/bias-show](/apis/particle/bias-show).
- Calculations in the lean object only include shows identified as containing political content.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/bias-publisher.json`](../../../catalog/models/particle/bias-publisher.json) · Store page: https://www.sandbase.ai/model/particle/bias-publisher
