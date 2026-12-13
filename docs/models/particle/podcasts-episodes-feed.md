# Particle Podcasts Episodes Feed API: pricing, parameters and code examples

`particle/podcasts-episodes-feed` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Use to poll for new episodes of a set of shows or topics as they are transcribed: a resumable, strictly ordered pull.

## Pricing

- **$0.01 per call** (USD)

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

The Particle Podcasts Episodes Feed API returns a strictly ordered, resumable stream of podcast episodes as they reach specific ingestion milestones such as transcription or segmentation. It requires at least one filtering criteria: a list of podcast IDs, topic paths, or a popularity threshold. Clients poll the feed incrementally by passing back an opaque cursor received from the previous response.

### Use cases

- Ingesting newly published podcast episodes into an internal search index as soon as they are fully transcribed.
- Monitoring brand mentions or industry news across specific show IDs in near-real time.
- Streaming newly segmented audio clips from top-charting podcasts based on popularity percentiles.
- Synchronizing newly processed episodes categorized under specific topic taxonomies like sports or technology.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "070de026f0f8a5745b94b26624d130daf588e679e8d3fb6e6ac4707c2dc56e5a",
      "capability": "podcasts/episodes/feed",
      "error": {
        "code": "missing_option",
        "message": "podcasts/episodes/feed requires one of podcast_ids or topic_ids or popularity_threshold.",
        "status": 400
      },
      "feedbackRef": "a2be5Fw8wVk",
      "feedbackToken": "v1.WyIwNzBkZTAyNmYwZjhhNTc0NWI5NGIyNjYyNGQxMzBkYWY1ODhlNjc5ZThkM2ZiNmU2YWM0NzA3YzJkYzU2ZTVhIiwicGFydGljbGUiLCJwb2RjYXN0cy9lcGlzb2Rlcy9mZWVkIiwxNzk3MTgwOTExXQ...",
      "provider": "particle"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List containing the response status, execution metadata, and data payloads or errors for the feed request. |
| `alexandria[].alexandriaId` | Unique 64-character hexadecimal identifier assigned to the specific query execution. |
| `alexandria[].capability` | Name of the requested API endpoint capability, such as podcasts/episodes/feed. |
| `alexandria[].error` | Object containing error details returned when the request fails validation or processing. |
| `alexandria[].error.code` | Machine-readable string identifying the error category, such as missing_option. |
| `alexandria[].error.message` | Human-readable description explaining why the feed request was rejected. |
| `alexandria[].error.status` | HTTP status code representing the error state, such as 400 for bad requests. |
| `alexandria[].feedbackRef` | Short alphanumeric reference string used for logging and tracking request diagnostics. |
| `alexandria[].feedbackToken` | Opaque signed token used to provide feedback or trace telemetry for the API call. |
| `alexandria[].provider` | Name of the underlying service provider fulfilling the query, such as particle. |

### Notes

- Requests must include at least one filter: `podcast_ids` (maximum 100), `topic_ids`, or `popularity_threshold` (percentile between 0 and 1 covering up to 100 shows).
- Pagination is handled via an opaque `cursor`; keep the same filter parameters across polling calls to ensure continuous ingestion ordering.
- Use `since` with an ISO 8601 timestamp to set the initial starting point when no cursor is provided, or omit it to start polling from the current time.
- For one-off date-range lookups rather than a polling stream, use [particle/podcasts-episodes-list](/apis/particle/podcasts-episodes-list).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-episodes-feed.json`](../../../catalog/models/particle/podcasts-episodes-feed.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-episodes-feed
