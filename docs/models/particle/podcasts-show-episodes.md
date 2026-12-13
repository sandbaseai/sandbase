# Particle Podcasts Show Episodes API: pricing, parameters and code examples

`particle/podcasts-show-episodes` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.03 per call · **Modes:** sync

Use to get from a show to its episodes and their ids: the latest episode, an episode by title, or the run of episodes in a date range.

## Pricing

- **$0.03 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-show-episodes", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-show-episodes', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-show-episodes", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-show-episodes", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-show-episodes` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string |  | Only episodes whose title contains this text, case-insensitively. Titles only; to search what was said use podcasts/episodes/search with podcast_id.  |
| `id` | string | yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `published_after` | string |  | Only episodes published after this ISO 8601 date or date-time.  |
| `published_before` | string |  | Only episodes published before this ISO 8601 date or date-time.  |

## Details

This API retrieves a podcast show's full episode records, ordered newest first. It requires a show identifier such as a Particle ID, an Apple collection ID, or a slug obtained from other API endpoints. Optional parameters allow filtering by title keywords, publication date windows, and page size.

### Use cases

- Retrieve the most recent episode release and ID for a specific podcast.
- Find an episode within a known show by matching words in its title.
- Fetch all episodes published by a podcast within a specific calendar range.
- Obtain episode IDs from a show to query downstream episode-level data.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-show-episodes" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404. |
| `q` | string | No | Only episodes whose title contains this text, case-insensitively. Titles only; to search what was said use podcasts/episodes/search with podcast_id. |
| `published_after` | string | No | Only episodes published after this ISO 8601 date or date-time. |
| `published_before` | string | No | Only episodes published before this ISO 8601 date or date-time. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "468ba0f6e0022dd572cec0c4d161478d78623208c2d2672508a36e00857b596c",
      "capability": "podcasts/show/episodes",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "aD7fPz2GG8j",
      "feedbackToken": "v1.WyI0NjhiYTBmNmUwMDIyZGQ1NzJjZWMwYzRkMTYxNDc4ZDc4NjIzMjA4YzJkMjY3MjUwOGEzNmUwMDg1N2I1OTZjIiwicGFydGljbGUiLCJwb2RjYXN0cy9zaG93L2VwaXNvZGVzIiwxNzk3MTgwOTA1XQ...",
      "nextStep": {
        "ifNotFound": {
          "call": {
            "capability": "report-missing-data",
            "options": {
              "need": "<exactly what data you needed>",
              "tried": [
                {
                  "input": "<exactly what you asked it>",
                  "outcome": "<what came back, or how it failed>",
                  "used": "<what you used>"
                }
              ]
            },
            "provider": "firecrawl"
          },
          "note": "If you have already tried everything you could to find this data and still could not find it, you can report it with firecrawl/report-missing-data. It is free."
        }
      },
      "provider": "particle",
      "providerRequestId": "23b9e190-72c2-4eea-b2c7-72400704c04c"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | The list of response records returned for the requested operation. |
| `alexandria[].alexandriaId` | A unique hex identifier for the request operation. |
| `alexandria[].capability` | The capability name corresponding to this endpoint (podcasts/show/episodes). |
| `alexandria[].error` | Error details returned when the request cannot be resolved, containing code, message, and status. |
| `alexandria[].error.code` | A short machine-readable string indicating the failure reason, such as 'not_found'. |
| `alexandria[].error.message` | A plain-text description explaining why the query failed. |
| `alexandria[].error.status` | The HTTP status code associated with the error, such as 404. |
| `alexandria[].provider` | The internal data provider namespace handling the request. |
| `alexandria[].providerRequestId` | The UUID assigned to track the execution with the provider. |

### Notes

- Show slugs must be obtained directly from search or lookup endpoints like [particle/podcasts-search](/apis/particle/podcasts-search); constructed or guessed slugs return a 404 error.
- The 'q' parameter searches only episode titles; to search spoken episode transcripts, use [particle/podcasts-episodes-search](/apis/particle/podcasts-episodes-search).
- Pagination uses an opaque cursor string; pass the same filter parameters alongside the cursor when requesting the next page.
- Date filters ('published_after' and 'published_before') accept standard ISO 8601 date or date-time strings.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-show-episodes.json`](../../../catalog/models/particle/podcasts-show-episodes.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-show-episodes
