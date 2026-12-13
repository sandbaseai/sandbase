# Particle Podcasts Segment API: pricing, parameters and code examples

`particle/podcasts-segment` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Use to see what a matched segment is (an interview, a topic discussion, an ad) and its time range.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-segment", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-segment', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-segment", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-segment", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-segment` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Segment id, from a search match or a segment list.  |

## Details

This API retrieves metadata for a single podcast segment, including its classification type, title, summary, and position within the episode recording. It requires a specific segment identifier passed in the request body.

### Use cases

- Identify whether a specific segment is an interview, topic discussion, or advertisement.
- Retrieve the start and end boundaries for an audio segment within an episode.
- Display title and summary details for a segment matched in search results.
- Inspect segment metadata prior to fetching its full spoken transcript.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-segment" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Segment id, from a search match or a segment list. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "60d68f523641060142117fa7bfd748f426269f203f23f7e92871331dd90a7e68",
      "capability": "podcasts/segment",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "avOJuWRbtve",
      "feedbackToken": "v1.WyI2MGQ2OGY1MjM2NDEwNjAxNDIxMTdmYTdiZmQ3NDhmNDI2MjY5ZjIwM2YyM2Y3ZTkyODcxMzMxZGQ5MGE3ZTY4IiwicGFydGljbGUiLCJwb2RjYXN0cy9zZWdtZW50IiwxNzk3MTgwOTA5XQ.VspuqWs...",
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
      "providerRequestId": "0b044868-1ac9-4f1d-a771-35e4c468138d"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List containing the capability execution results and metadata. |
| `alexandria[].capability` | Name of the requested service capability, here podcasts/segment. |
| `alexandria[].provider` | Name of the underlying data provider handling the request. |
| `alexandria[].providerRequestId` | Unique UUID assigned to the request by the provider. |
| `alexandria[].error.code` | Error classification string returned when an operation fails, such as not_found. |
| `alexandria[].error.message` | Human-readable description explaining the error and suggested resolution. |
| `alexandria[].error.status` | HTTP status code associated with the error, such as 404. |
| `alexandria[].feedbackToken` | Opaque authentication token string used when logging feedback about the query result. |

### Notes

- The id parameter requires an existing segment identifier, typically retrieved from endpoints such as [particle/podcasts-episode-segments](/apis/particle/podcasts-episode-segments) or search queries.
- This endpoint provides segment structural metadata and time ranges; to obtain the actual spoken text, call [particle/podcasts-segment-transcript](/apis/particle/podcasts-segment-transcript).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-segment.json`](../../../catalog/models/particle/podcasts-segment.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-segment
