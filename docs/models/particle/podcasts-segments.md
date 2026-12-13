# Particle Podcasts Segments API: pricing, parameters and code examples

`particle/podcasts-segments` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Use to pull one kind of section across a show: every interview, every ad read, every topic discussion in a date range.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-segments"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-segments', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-segments", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-segments", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/particle/podcasts-segments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `type` | string |  | Only this segment type.  |
| `limit` | number |  | Maximum records to return.  |
| `since` | string |  | Only episodes published on or after this ISO 8601 date or date-time.  |
| `until` | string |  | Only episodes published before this ISO 8601 date or date-time. A bare date covers that whole UTC day.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `episode_id` | string |  | Only segments of one episode, by slug or id.  |
| `podcast_id` | string |  | Only segments from one show, by slug, id or Apple collection id.  |

## Details

This endpoint retrieves podcast episode segments filtered by specific criteria across shows and episodes. It does not provide an unfiltered global feed; requests must include at least one identifier or category filter such as an episode ID, podcast ID, or segment type. Optional publication date ranges and pagination parameters allow narrowing the returned segments.

### Use cases

- Extract every intro or outro segment from a podcast show across its entire catalog.
- Track all advertisement read segments broadcast across selected shows over a given date range.
- Collect interview segments matching a specific topic across multiple episodes.
- Audit recurring structural segments within a show using cursor-based pagination.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-segments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `episode_id` | string | No | Only segments of one episode, by slug or id. |
| `podcast_id` | string | No | Only segments from one show, by slug, id or Apple collection id. |
| `type` | string | No | Only this segment type. |
| `since` | string | No | Only episodes published on or after this ISO 8601 date or date-time. |
| `until` | string | No | Only episodes published before this ISO 8601 date or date-time. A bare date covers that whole UTC day. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "89b0eca6c6042315c1401cc5ac52d64f9e32c4ca1fb6778d831dd4045d56da7b",
      "capability": "podcasts/segments",
      "error": {
        "code": "missing_option",
        "message": "podcasts/segments requires one of episode_id or podcast_id or type.",
        "status": 400
      },
      "feedbackRef": "aYuBMlugrAW",
      "feedbackToken": "v1.WyI4OWIwZWNhNmM2MDQyMzE1YzE0MDFjYzVhYzUyZDY0ZjllMzJjNGNhMWZiNjc3OGQ4MzFkZDQwNDVkNTZkYTdiIiwicGFydGljbGUiLCJwb2RjYXN0cy9zZWdtZW50cyIsMTc5NzE4MDkxN10.uRBIU0...",
      "provider": "particle"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | A list of response execution results and metadata for the requested segment query. |
| `alexandria[].alexandriaId` | A unique hex-encoded identifier for the specific API execution record. |
| `alexandria[].capability` | The API capability name that processed the request, in this case 'podcasts/segments'. |
| `alexandria[].error` | An object containing error details when a required filter parameter is omitted or invalid. |
| `alexandria[].error.code` | The machine-readable error string, such as 'missing_option'. |
| `alexandria[].error.message` | A plain English description explaining the validation failure or missing parameter requirement. |
| `alexandria[].error.status` | The HTTP status code associated with the error condition, such as 400. |
| `alexandria[].feedbackToken` | An opaque string token associated with the request execution for tracking and diagnostics. |

### Notes

- Requests require at least one of `episode_id`, `podcast_id`, or `type` to be provided; omitting all three results in a 400 `missing_option` error.
- Date boundaries (`since` and `until`) must be formatted as ISO 8601 strings, where a bare date covers the full 24 hours of that UTC day.
- Pagination uses an opaque `cursor` string and a configurable `limit` parameter; pass the same filter parameters alongside the cursor when fetching subsequent pages.
- To inspect the complete structural breakdown of a single episode rather than searching across episodes, use [particle/podcasts-episode-segments](/apis/particle/podcasts-episode-segments).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-segments.json`](../../../catalog/models/particle/podcasts-segments.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-segments
