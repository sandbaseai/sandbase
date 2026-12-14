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
  -d '{"model": "particle/people-guest-appearances", "id": "ryan-day"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/people-guest-appearances', {'id': 'ryan-day'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/people-guest-appearances", {
  "id": "ryan-day"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/people-guest-appearances", sandbase.Params{
	"id": "ryan-day",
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

Returns a reverse-chronological list of podcast episodes where a specified person appeared as a guest. Requests require a person slug, entity slug, or encoded ID, with optional filters for show, topic, date range, minimum speaking time, and brand suitability tier.

### Use cases

- Track all recent media tours and podcast interview appearances for a public figure or executive.
- Filter a guest's appearances to only include episodes where they spoke for a meaningful duration.
- Screen guest appearances against brand safety thresholds using IAB suitability tiers.
- Retrieve episode IDs to inspect exact spoken dialogue using the transcript API.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/people-guest-appearances" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "ryan-day"}'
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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "r.4gfFCT",
  "data": [
    {
      "episode": {
        "duration_seconds": 2661,
        "id": "4mjba5VacbRLUF92tzxCIL",
        "podcast": {
          "id": "4SWPCyE8e1n8YhkrlBXlK3",
          "image_url": "https://cdn.particle.pro/url/media/928b0210-1c60-525f-98e5-6fa99365cc9f/a50c3eb8dd4d2b24675dd119387552215ead1d6b271dc567cf27ae57b5677b7e",
          "slug": "the-herd",
          "title": "The Herd with Colin Cowherd"
        },
        "published_at": "2026-10-16T19:34:33Z",
        "slug": "the-herd-hour-3-ryan-day-on-facing-5-indiana",
        "title": "THE HERD – HOUR 3 – Ryan Day on Facing #5 Indiana",
        "web_url": "https://radar.particle.pro/podcasts/the-herd/episodes/the-herd-hour-3-ryan-day-on-facing-5-indiana"
      },
      "podcast": {
        "id": "4SWPCyE8e1n8YhkrlBXlK3",
        "image_url": "https://cdn.particle.pro/url/media/928b0210-1c60-525f-98e5-6fa99365cc9f/a50c3eb8dd4d2b24675dd119387552215ead1d6b271dc567cf27ae57b5677b7e",
        "slug": "the-herd",
        "title": "The Herd with Colin Cowherd"
      },
      "speaking_seconds": 324.020999957,
      "suitability_tier": "SAFE"
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].episode.id` | Unique identifier for the podcast episode. |
| `data[].episode.title` | Title of the episode featuring the guest. |
| `data[].episode.published_at` | Publication timestamp of the episode in ISO 8601 format. |
| `data[].episode.duration_seconds` | Total duration of the episode in seconds. |
| `data[].podcast.title` | Title of the podcast show where the appearance occurred. |
| `data[].speaking_seconds` | Total duration of identified speaking time by the guest in seconds. |
| `data[].suitability_tier` | Evaluated IAB Tech Lab brand-suitability tier for the appearance. |
| `cursor` | Opaque pagination token to pass in subsequent requests to retrieve the next page. |
| `has_more` | Boolean indicating whether additional records are available beyond the current page. |

### Notes

- The `id` parameter accepts a person slug, knowledge-graph entity slug, or encoded person ID.
- Pagination uses cursor tokens; when `has_more` is true, pass the returned `cursor` string along with all original query filters.
- To read what the guest said during an appearance, pass `data[].episode.id` and the person's name to [particle/podcasts-transcript](/apis/particle/podcasts-transcript).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/people-guest-appearances.json`](../../../catalog/models/particle/people-guest-appearances.json) · Store page: https://www.sandbase.ai/model/particle/people-guest-appearances
