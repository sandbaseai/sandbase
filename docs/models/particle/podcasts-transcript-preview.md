# Particle Podcasts Transcript Preview API: pricing, parameters and code examples

`particle/podcasts-transcript-preview` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.03 per call · **Modes:** sync

Use to read what was being said at a timestamp, or the opening of an episode, at a fifth of the full transcript's price.

## Pricing

- **$0.03 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-transcript-preview", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-transcript-preview', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-transcript-preview", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-transcript-preview", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-transcript-preview` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `at` | number |  | A moment in the episode, in seconds. Returns the latest segment starting at or before it; a moment outside the episode clamps to the first or last segment. Omit for the opening segment.  |
| `id` | string | yes | Episode slug or id: episode.id on a search match, or id on an episode list row. A podcast slug is not an episode id.  |
| `format` | string |  | Output format: dialogue (speaker-attributed JSON lines, the shape described here), text (Speaker: text lines), or srt (SubRip). The text and srt bodies are not the lines shape.  |

## Details

Returns a single transcript segment preview from a podcast episode instead of the full episode transcript. It requires an episode ID or slug, with optional parameters to target a specific timestamp and choose the output format.

### Use cases

- Preview the opening segment of a podcast episode to verify transcript quality before fetching the full text.
- Retrieve dialogue around a specific timestamp to display a brief quotation or audio snippet.
- Fetch SubRip (SRT) subtitle lines for a localized section of an episode.
- Inspect speaker attribution lines at a known moment in a show without downloading entire episode files.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-transcript-preview" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Episode slug or id: episode.id on a search match, or id on an episode list row. A podcast slug is not an episode id. |
| `at` | number | No | A moment in the episode, in seconds. Returns the latest segment starting at or before it; a moment outside the episode clamps to the first or last segment. Omit for the opening segment. |
| `format` | string | No | Output format: dialogue (speaker-attributed JSON lines, the shape described here), text (Speaker: text lines), or srt (SubRip). The text and srt bodies are not the lines shape. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "3b58f54eb0524f83240ab4753271bd85a1ef8deb08e4fbfd26d7f4c95e94709e",
      "capability": "podcasts/transcript/preview",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "aGHgHgUORLp",
      "feedbackToken": "v1.WyIzYjU4ZjU0ZWIwNTI0ZjgzMjQwYWI0NzUzMjcxYmQ4NWExZWY4ZGViMDhlNGZiZmQyNmQ3ZjRjOTVlOTQ3MDllIiwicGFydGljbGUiLCJwb2RjYXN0cy90cmFuc2NyaXB0L3ByZXZpZXciLDE3OTcxOD...",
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
      "providerRequestId": "e651e2ef-4533-4e16-9bc6-70a5895187b2"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria` | List of response objects and execution details returned for the requested episode. |
| `alexandria[].alexandriaId` | Unique tracking hash identifier for the query execution. |
| `alexandria[].capability` | The specific capability invoked, here set to 'podcasts/transcript/preview'. |
| `alexandria[].error` | Error details object returned when the episode ID cannot be resolved. |
| `alexandria[].error.code` | Error classification code, such as 'not_found'. |
| `alexandria[].error.message` | Human-readable explanation of why the preview request failed. |
| `alexandria[].error.status` | HTTP status code integer associated with the response error. |
| `alexandria[].feedbackToken` | Encoded diagnostic and feedback token for referencing this specific request. |
| `alexandria[].providerRequestId` | UUID assigned by the underlying data provider to trace the query. |

### Notes

- Episode IDs and slugs must be obtained from search endpoints like [particle/podcasts-episodes-search](/apis/particle/podcasts-episodes-search); show slugs will return a 404 error.
- The 'at' parameter accepts seconds as a number; values outside the episode length clamp automatically to the first or last segment, and omitting it defaults to the opening segment.
- Supports 'dialogue', 'text', and 'srt' formats via the 'format' parameter, returning speaker-attributed JSON lines or raw text strings respectively.
- To retrieve the entire episode transcript rather than a single segment preview, use [particle/podcasts-transcript](/apis/particle/podcasts-transcript).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-transcript-preview.json`](../../../catalog/models/particle/podcasts-transcript-preview.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-transcript-preview
