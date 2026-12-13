# Particle Podcasts Episode Clips API: pricing, parameters and code examples

`particle/podcasts-episode-clips` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Use for the quotable moments of an episode as bounded, playable ranges with a kind and a speaker.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-episode-clips", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-episode-clips', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-episode-clips", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-episode-clips", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-episode-clips` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Episode slug or id: episode.id on a search match, or id on an episode list row. A podcast slug is not an episode id.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |

## Details

This API returns the highlight clips of a podcast episode ordered by engagement score, providing bounded audio ranges, speaker attributions, and clip categories. It requires an episode ID or slug, along with optional pagination parameters.

### Use cases

- Extract engaging soundbites to generate audio previews for social sharing.
- Route listeners directly to high-impact moments within an episode player.
- Index quotable segments along with designated speakers for editorial review.
- Populate short-form audio discovery feeds using ranked episode highlights.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-episode-clips" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Episode slug or id: episode.id on a search match, or id on an episode list row. A podcast slug is not an episode id. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "cbf37edc0f838b23b57bcb668a23432a6eaccf58b6ca2f5ba4cd796bf6a659e6",
      "capability": "podcasts/episode/clips",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "abmhLARZ5M9",
      "feedbackToken": "v1.WyJjYmYzN2VkYzBmODM4YjIzYjU3YmNiNjY4YTIzNDMyYTZlYWNjZjU4YjZjYTJmNWJhNGNkNzk2YmY2YTY1OWU2IiwicGFydGljbGUiLCJwb2RjYXN0cy9lcGlzb2RlL2NsaXBzIiwxNzk3MTgwOTE1XQ...",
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
      "providerRequestId": "cd1a843e-62f0-4344-b8ce-c09ae38d6fd7"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique hex identifier string for the executed request. |
| `alexandria[].capability` | The capability called, here set to "podcasts/episode/clips". |
| `alexandria[].error.code` | Standard error code string representing the failure type, such as "not_found". |
| `alexandria[].error.message` | Human-readable explanation of why the episode could not be retrieved. |
| `alexandria[].error.status` | HTTP status code integer associated with the response error. |
| `alexandria[].feedbackRef` | Short tracking identifier string for logging and diagnosing query execution. |
| `alexandria[].provider` | Name of the upstream data provider handling the request. |
| `alexandria[].providerRequestId` | UUID string assigned by the provider to trace the request. |

### Notes

- Pass a valid episode ID or slug obtained from endpoints like [particle/podcasts-episodes-search](/apis/particle/podcasts-episodes-search) or [particle/podcasts-episodes-list](/apis/particle/podcasts-episodes-list); podcast show slugs will result in a 404 error.
- Pagination is handled via the `cursor` string and `limit` integer parameters; keep the same filter parameters when passing a cursor to fetch the next page.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-episode-clips.json`](../../../catalog/models/particle/podcasts-episode-clips.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-episode-clips
