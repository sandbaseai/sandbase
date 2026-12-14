# Particle People Guest Appearances API: pricing, parameters and code examples

`particle/people-guest-appearances` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.03 per call · **Modes:** sync

Use for where someone has appeared, episode by episode, to read what they said: take episode.id to podcasts/transcript with speaker set to their name.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/people-guest-appearances", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/people-guest-appearances', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/people-guest-appearances", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/people-guest-appearances", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/people-guest-appearances` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Person slug (recommended), the person's knowledge-graph entity slug, or the encoded person id.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `topic_id` | string |  | Only appearances on episodes under this topic.  |
| `podcast_id` | string |  | Only appearances on one show.  |
| `published_after` | string |  | Only episodes published after this ISO 8601 date or date-time.  |
| `published_before` | string |  | Only episodes published before this ISO 8601 date or date-time.  |
| `min_speaking_seconds` | number |  | Only appearances with at least this much identified speaking time.  |
| `suitability_tier_max` | string |  | Only appearances on podcasts at or below this IAB Tech Lab brand-suitability tier.  |

## Details

The episodes the guest appeared on, most recent first, each with the show, speaking time and the show's bias and suitability tier when evaluated.

### When to use

Use for where someone has appeared, episode by episode, to read what they said: take episode.id to podcasts/transcript with speaker set to their name.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/people-guest-appearances" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Person slug (recommended), the person's knowledge-graph entity slug, or the encoded person id. |
| `podcast_id` | string | No | Only appearances on one show. |
| `topic_id` | string | No | Only appearances on episodes under this topic. |
| `published_after` | string | No | Only episodes published after this ISO 8601 date or date-time. |
| `published_before` | string | No | Only episodes published before this ISO 8601 date or date-time. |
| `suitability_tier_max` | string | No | Only appearances on podcasts at or below this IAB Tech Lab brand-suitability tier. |
| `min_speaking_seconds` | number | No | Only appearances with at least this much identified speaking time. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "episode": {},
      "podcast": {},
      "speaking_seconds": 0,
      "bias": "<bias>",
      "suitability_tier": "<suitability_tier>"
    }
  ]
}
```

### Notes

- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/people-guest-appearances.json`](../../../catalog/models/particle/people-guest-appearances.json) · Store page: https://www.sandbase.ai/model/particle/people-guest-appearances
