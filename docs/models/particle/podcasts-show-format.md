# Particle Podcasts Show Format API: pricing, parameters and code examples

`particle/podcasts-show-format` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.03 per call · **Modes:** sync

Use for the exact rates and distributions behind a show's format: how often it has guests, how long episodes run, how often it posts and on which days.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-show-format", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-show-format', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-show-format", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-show-format", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-show-format` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404.  |

## Details

The show's format breakdown, returned directly: guest and panel rates, detected formats, ad and video presence, episode length percentiles, cadence, post-day histogram and the sample sizes behind each. 404 when not yet computed.

### When to use

Use for the exact rates and distributions behind a show's format: how often it has guests, how long episodes run, how often it posts and on which days. The compact form rides on every show record as format.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-show-format" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "guest_frequency": "<guest_frequency>",
  "guest_episode_rate": 0,
  "panel_episode_rate": 0,
  "call_in_episode_rate": 0,
  "signals": [],
  "has_ads": false,
  "ad_episode_rate": 0,
  "has_video": false,
  "avg_episode_minutes": 0,
  "episode_minutes_p25": 0,
  "episode_minutes_median": 0,
  "episode_minutes_p75": 0,
  "episodes_per_week": 0,
  "publish_days": {},
  "publishing_status": "<publishing_status>",
  "episode_count": 0,
  "analyzed_episodes": 0,
  "first_episode_published_at": "<first_episode_published_at>",
  "latest_episode_published_at": "<latest_episode_published_at>",
  "computed_at": "<computed_at>"
}
```

### Notes

- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-show-format.json`](../../../catalog/models/particle/podcasts-show-format.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-show-format
