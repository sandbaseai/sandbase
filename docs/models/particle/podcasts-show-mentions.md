# Particle Podcasts Show Mentions API: pricing, parameters and code examples

`particle/podcasts-show-mentions` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.03 per call · **Modes:** sync

Use for how much one show talks about a person or company: an episode-level roll-up inside one podcast.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-show-mentions", "id": "the-daily"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-show-mentions', {'id': 'the-daily'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-show-mentions", {
  "id": "the-daily"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-show-mentions", sandbase.Params{
	"id": "the-daily",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-show-mentions` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404.  |
| `role` | string |  | Constrain how the entity participates.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `entity_id` | string |  | Entity slug (sam-altman, openai) or id.  |
| `company_id` | string |  | Company slug, domain or id; resolves to its linked entity.  |
| `published_after` | string |  | Only episodes published after this ISO 8601 date or date-time.  |
| `published_before` | string |  | Only episodes published before this ISO 8601 date or date-time.  |

## Details

Returns an episode-level list of mentions for a specified entity or company within a single podcast show, sorted with the newest episodes first. It requires a show identifier alongside an entity or company identifier to isolate mentions to that specific podcast. Results include per-episode occurrence counts, entity salience scores, and episode metadata.

### Use cases

- Measure how frequently a specific company is discussed across all episodes of an industry podcast.
- Track the salience and narrative prominence of a public figure within a news show over time.
- Filter an interview podcast for episodes where a specific person participated as an invited guest.
- Identify recent episodes of a show that focused heavily on a target organization for media monitoring.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-show-mentions" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "the-daily", "entity_id": "sam-altman"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404. |
| `entity_id` | string | No | Entity slug (sam-altman, openai) or id. |
| `company_id` | string | No | Company slug, domain or id; resolves to its linked entity. |
| `role` | string | No | Constrain how the entity participates. |
| `published_after` | string | No | Only episodes published after this ISO 8601 date or date-time. |
| `published_before` | string | No | Only episodes published before this ISO 8601 date or date-time. |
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
        "clip_count": 8,
        "duration_seconds": 2886.426122445,
        "has_transcript": true,
        "id": "50qcCytkCw6w8ou8BmmzNP",
        "published_at": "2026-12-12T11:00:00Z",
        "segment_count": 18,
        "slug": "sarah-huckabee-sanders-says-maga-isnt-dead-2",
        "title": "Sarah Huckabee Sanders Says MAGA Isn’t Dead",
        "transcript_status": "transcribed"
      },
      "occurrences": 3,
      "salience": 0.25
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | An opaque pagination token to pass into subsequent requests to retrieve the next page of results. |
| `has_more` | A boolean indicating whether additional matching records exist beyond the current page. |
| `data[].occurrences` | The total number of times the target entity was mentioned in the episode. |
| `data[].salience` | A decimal score representing the entity's relevance or prominence within the episode's content. |
| `data[].episode.id` | The unique identifier for the podcast episode. |
| `data[].episode.title` | The title of the episode containing the mentions. |
| `data[].episode.published_at` | The ISO 8601 UTC timestamp indicating when the episode was published. |
| `data[].episode.duration_seconds` | The total playback length of the episode in seconds. |
| `data[].episode.has_transcript` | A boolean flag indicating whether a text transcript is available for the episode. |
| `data[].episode.transcript_status` | The current processing status of the episode's transcript, such as 'transcribed'. |

### Notes

- Show `id` accepts a Particle slug, Particle ID, or Apple collection ID, but slugs must be retrieved from API responses rather than manually constructed to avoid 404 errors.
- Results support cursor-based pagination; supply `cursor` on subsequent calls alongside the original query parameters.
- Publishing dates can be restricted using ISO 8601 formatted strings in `published_after` and `published_before`.
- To extract exact dialogue lines and transcript quotes across multiple shows, use [particle/podcasts-mentions](/apis/particle/podcasts-mentions) instead.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-show-mentions.json`](../../../catalog/models/particle/podcasts-show-mentions.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-show-mentions
