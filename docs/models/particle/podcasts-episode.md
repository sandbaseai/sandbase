# Particle Podcasts Episode API: pricing, parameters and code examples

`particle/podcasts-episode` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Use episode.id from a search match to get the full record and, when available, its web URL or direct audio stream.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-episode", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-episode', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-episode", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-episode", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-episode` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Episode slug or id: episode.id on a search match, or id on an episode list row. A podcast slug is not an episode id.  |

## Details

This endpoint returns detailed metadata for an individual podcast episode, including show details, publication date, runtime duration, speakers, topics, and available media links. It requires an episode identifier or slug, which can be retrieved from search or episode listing endpoints. Direct audio streams and web URLs are returned only when available.

### Use cases

- Look up full episode metadata using an episode ID retrieved from a search match.
- Retrieve direct audio stream URLs or web links for player playback when available.
- Identify the featured speakers and topics assigned to a specific podcast episode.
- Verify episode publication dates and duration lengths for catalog synchronization.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-episode" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Episode slug or id: episode.id on a search match, or id on an episode list row. A podcast slug is not an episode id. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "889093cbd6c111962df7158a1b8ba5c8ae14be9c63552344aeb5a4a3d0d29e25",
      "capability": "podcasts/episode",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "a6Yi68Ssccq",
      "feedbackToken": "v1.WyI4ODkwOTNjYmQ2YzExMTk2MmRmNzE1OGExYjhiYTVjOGFlMTRiZTljNjM1NTIzNDRhZWI1YTRhM2QwZDI5ZTI1IiwicGFydGljbGUiLCJwb2RjYXN0cy9lcGlzb2RlIiwxNzk3MTgwOTA0XQ.qoaOObL...",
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
      "providerRequestId": "d0bff4dd-12ae-4dc0-ab89-aef571d43ac6"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria` | List of response objects returned for the requested episode lookup operations. |
| `alexandria[].alexandriaId` | Unique internal hash string identifying this specific query result. |
| `alexandria[].capability` | The API capability executed for the request, such as 'podcasts/episode'. |
| `alexandria[].error.code` | Machine-readable error classification string, such as 'not_found'. |
| `alexandria[].error.message` | Human-readable description explaining why the episode lookup failed. |
| `alexandria[].error.status` | HTTP status code representing the error state, such as 404. |
| `alexandria[].feedbackToken` | Opaque authentication token string used when submitting feedback regarding the result. |
| `alexandria[].provider` | Identifier name of the data provider that serviced the request. |
| `alexandria[].providerRequestId` | UUID assigned by the underlying provider to trace the lookup execution. |

### Notes

- The 'id' parameter must be an episode slug or ID obtained from [particle/podcasts-episodes-search](/apis/particle/podcasts-episodes-search) or an episode list, not a podcast show slug.
- Direct audio streaming links and episode web URLs are optional and not guaranteed to be present for every episode.
- If you require spoken text and timing data instead of episode metadata, use [particle/podcasts-transcript](/apis/particle/podcasts-transcript).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-episode.json`](../../../catalog/models/particle/podcasts-episode.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-episode
