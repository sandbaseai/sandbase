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
  -d '{"model": "particle/podcasts-show-format", "id": "the-daily"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-show-format', {'id': 'the-daily'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-show-format", {
  "id": "the-daily"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-show-format", sandbase.Params{
	"id": "the-daily",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-show-format` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404.  |

## Details

This endpoint returns detailed structural metrics and format distributions for a specific podcast, including guest frequency, episode duration percentiles, and publishing cadence. It requires a podcast identifier such as a slug, Particle ID, or Apple collection ID. If metrics have not yet been computed for the requested podcast, the endpoint returns a 404 status code.

### Use cases

- Screen podcasts for guest appearance opportunities by evaluating guest presence rates and interview signals.
- Forecast advertising delivery schedules using day-of-week publishing counts and weekly episode frequency.
- Filter podcast catalogs by episode duration percentiles and whether the show includes video.
- Determine show activity and regular posting habits using publishing status and release frequency metrics.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-show-format" \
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
  "ad_episode_rate": 0.81,
  "analyzed_episodes": 3063,
  "avg_episode_minutes": 33,
  "call_in_episode_rate": 0.01,
  "computed_at": "2026-12-14T10:52:26.306623Z",
  "episode_count": 3063,
  "episode_minutes_median": 31,
  "episode_minutes_p25": 27,
  "episode_minutes_p75": 37,
  "episodes_per_week": 7.08,
  "first_episode_published_at": "2017-02-01T10:18:28Z",
  "guest_episode_rate": 0.92,
  "guest_frequency": "always",
  "has_ads": true,
  "has_video": true,
  "latest_episode_published_at": "2026-12-14T10:45:00Z",
  "panel_episode_rate": 0,
  "publish_days": {
    "friday": 518,
    "monday": 477,
    "saturday": 173,
    "sunday": 337,
    "thursday": 523,
    "tuesday": 514,
    "wednesday": 521
  },
  "publishing_status": "active",
  "signals": [
    "interview"
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `guest_episode_rate` | Decimal proportion between 0 and 1 indicating how often analyzed episodes feature guests. |
| `avg_episode_minutes` | Average length of an episode measured in minutes. |
| `episode_minutes_median` | Median episode duration in minutes. |
| `episodes_per_week` | Average number of episodes published per week. |
| `has_video` | Boolean indicator showing whether the podcast publishes video episodes. |
| `ad_episode_rate` | Decimal proportion between 0 and 1 indicating the share of analyzed episodes containing ads. |
| `publish_days` | Key-value mapping of weekdays to the total count of episodes published on each day. |
| `signals[]` | List of detected podcast style and format tags, such as interview. |
| `computed_at` | ISO 8601 UTC timestamp recording when the format breakdown was calculated. |

### Notes

- The id parameter accepts a Particle slug, Particle ID, or numeric Apple collection ID; slugs must come directly from API responses rather than being manually generated.
- Requests return a 404 status code if format analysis has not yet been processed for the target show.
- A compact version of this format data is also included directly on show records returned by [particle/podcasts-show](/apis/particle/podcasts-show).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-show-format.json`](../../../catalog/models/particle/podcasts-show-format.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-show-format
