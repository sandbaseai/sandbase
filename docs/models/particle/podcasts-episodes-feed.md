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

The Particle Podcasts Episodes Feed delivers an ordered, resumable stream of podcast episodes as they reach specific ingestion milestones. Callers must supply at least one filter criterion—such as show IDs, topic paths, or a popularity threshold—to restrict the feed scope. Subsequent requests use an opaque cursor to fetch only new or newly processed episodes since the previous check.

### Use cases

- Polling for new episodes from a selected set of up to 100 podcast shows as soon as transcripts are available.
- Streaming newly transcribed audio across specific topic taxonomies to trigger downstream NLP workflows.
- Ingesting fresh episodes from top-percentile podcasts in real time for content monitoring systems.
- Embedding transcripts and segment metadata incrementally as episodes reach full processing completion.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-episodes-feed" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"podcast_ids": "1T88vwYCcGD71j6IkLI3SQ"}'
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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "MTc5NzI2MjY4NjY4NzQ0Nzo",
  "data": [],
  "has_more": false
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | An opaque string used to retrieve the next batch of episodes in chronological ingestion order. |
| `data` | An array of episode objects that reached the specified milestone since the provided cursor or timestamp. |
| `has_more` | A boolean indicating whether additional records are available to fetch immediately. |

### Notes

- At least one filter (`podcast_ids`, `topic_ids`, or `popularity_threshold`) must be included in the request, covering at most 100 shows total.
- When polling with a returned `cursor`, all original filter parameters must be retained across requests.
- If no episodes match during the polling window, `data` returns an empty array with `has_more` set to `false` and a fresh `cursor` for subsequent checks.
- For one-off static lookups by date rather than an ingestion-ordered stream, use [particle/podcasts-episodes-list](/apis/particle/podcasts-episodes-list).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-episodes-feed.json`](../../../catalog/models/particle/podcasts-episodes-feed.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-episodes-feed
