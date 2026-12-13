# Particle Podcasts Episode Topics API: pricing, parameters and code examples

`particle/podcasts-episode-topics` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.03 per call · **Modes:** sync

Use to classify an episode by subject area, or to pick up a topic_id for filtering shows and episodes.

## Pricing

- **$0.03 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-episode-topics", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-episode-topics', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-episode-topics", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-episode-topics", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-episode-topics` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Episode slug or id: episode.id on a search match, or id on an episode list row. A podcast slug is not an episode id.  |
| `limit` | number |  | Maximum records to return. Omit for all of them.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |

## Details

The Particle Podcasts Episode Topics endpoint returns the taxonomy topics associated with a podcast episode. It requires an episode slug or ID passed in the request body. Optional pagination parameters allow control over the result batch size.

### Use cases

- Classify a specific podcast episode under subject and content taxonomy categories.
- Retrieve topic IDs from an episode to filter related shows and episodes.
- Analyze content thematic distribution across an ongoing podcast catalog.
- Enrich episode metadata cards with tagged taxonomy subjects in media applications.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-episode-topics" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Episode slug or id: episode.id on a search match, or id on an episode list row. A podcast slug is not an episode id. |
| `limit` | number | No | Maximum records to return. Omit for all of them. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "69d65351e3befffcee5b73b973eba9f44c0e3226bcfd8af53552b048f66d7a3d",
      "capability": "podcasts/episode/topics",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "a_2WpoK9UtI",
      "feedbackToken": "v1.WyI2OWQ2NTM1MWUzYmVmZmZjZWU1YjczYjk3M2ViYTlmNDRjMGUzMjI2YmNmZDhhZjUzNTUyYjA0OGY2NmQ3YTNkIiwicGFydGljbGUiLCJwb2RjYXN0cy9lcGlzb2RlL3RvcGljcyIsMTc5NzE4MDkxM1...",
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
      "providerRequestId": "586bca4c-105f-462e-9920-1657d26b43af"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | An array containing operational metadata, response payloads, or error states for the request. |
| `alexandria[].capability` | The capability identifier indicating the executed API operation. |
| `alexandria[].error.code` | A short machine-readable string describing the error type when a query fails. |
| `alexandria[].error.message` | A human-readable message explaining the reason for the error and suggested correction. |
| `alexandria[].error.status` | The HTTP status code associated with the error condition. |
| `alexandria[].provider` | The underlying data provider providing the record execution. |
| `alexandria[].providerRequestId` | The identifier assigned by the provider to track the specific upstream request. |

### Notes

- The 'id' parameter must be an episode slug or episode ID obtained from [particle/podcasts-episodes-search](/apis/particle/podcasts-episodes-search) or episode lists; a podcast show slug will return a 404 not_found error.
- When the 'limit' parameter is omitted, the endpoint returns all taxonomy topics associated with the episode.
- Pagination uses an opaque 'cursor' string returned from prior requests, which must be submitted alongside the same initial filters.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-episode-topics.json`](../../../catalog/models/particle/podcasts-episode-topics.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-episode-topics
