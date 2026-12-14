# Particle Podcasts Episodes Feed API: pricing, parameters and code examples

`particle/podcasts-episodes-feed` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Use to poll for new episodes of a set of shows or topics as they are transcribed: a resumable, strictly ordered pull.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-episodes-feed"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-episodes-feed', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-episodes-feed", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-episodes-feed", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/particle/podcasts-episodes-feed` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Maximum records to return.  |
| `since` | string |  | ISO 8601 start when no cursor is supplied. Omit both to start from now.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `include` | string |  | Heavy relations to embed per episode, comma-separated: transcript, segments, clips, or all. Only valid when the milestone guarantees the data.  |
| `milestone` | string |  | Deliver episodes once they reach this ingestion stage; ordered discovered, transcribed, segmented, fully_ingested.  |
| `topic_ids` | string |  | Topics to follow, comma-separated slug paths (sports/football), ids or path hashes. A topic matches its descendants.  |
| `podcast_ids` | string |  | Shows to follow, comma-separated slugs or ids, at most 100.  |
| `popularity_threshold` | number |  | Follow the most popular shows at or above this percentile, in (0, 1). The feed covers at most 100 shows in total.  |

## Details

Episodes that reached the milestone since the cursor, in ingestion order, with a cursor to poll again.

### When to use

Use to poll for new episodes of a set of shows or topics as they are transcribed: a resumable, strictly ordered pull. A filter is required. For a one-off list by date use podcasts/episodes/list.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-episodes-feed" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `milestone` | string | No | Deliver episodes once they reach this ingestion stage; ordered discovered, transcribed, segmented, fully_ingested. |
| `podcast_ids` | string | No | Shows to follow, comma-separated slugs or ids, at most 100. |
| `topic_ids` | string | No | Topics to follow, comma-separated slug paths (sports/football), ids or path hashes. A topic matches its descendants. |
| `popularity_threshold` | number | No | Follow the most popular shows at or above this percentile, in (0, 1). The feed covers at most 100 shows in total. |
| `since` | string | No | ISO 8601 start when no cursor is supplied. Omit both to start from now. |
| `include` | string | No | Heavy relations to embed per episode, comma-separated: transcript, segments, clips, or all. Only valid when the milestone guarantees the data. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "id": "<id>",
      "slug": "<slug>",
      "title": "<title>",
      "description": "<description>",
      "published_at": "<published_at>",
      "duration_seconds": 0,
      "explicit": false,
      "has_transcript": false,
      "language": "<language>",
      "episode_number": 0,
      "image_url": "<image_url>",
      "url": "<url>",
      "audio_url": "<audio_url>",
      "podcast": {},
      "speakers": [],
      "topics": [],
      "segments": [],
      "clips": [],
      "transcript": {},
      "videos": [],
      "clip_count": 0,
      "entity_count": 0,
      "segment_count": 0
    }
  ]
}
```

### Notes

- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-episodes-feed.json`](../../../catalog/models/particle/podcasts-episodes-feed.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-episodes-feed
