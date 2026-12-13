# Particle Podcasts Clip Transcript API: pricing, parameters and code examples

`particle/podcasts-clip-transcript` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.03 per call · **Modes:** sync

Use to quote a clip verbatim with speaker labels, or export it as subtitles with format srt.

## Pricing

- **$0.03 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-clip-transcript", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-clip-transcript', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-clip-transcript", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-clip-transcript", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-clip-transcript` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Clip id.  |
| `format` | string |  | Output format: dialogue (speaker-attributed JSON lines, the shape described here), text (Speaker: text lines), or srt (SubRip). The text and srt bodies are not the lines shape.  |

## Details

The Particle Podcasts Clip Transcript API retrieves the transcript for a specific podcast clip. It requires a clip identifier and can format output as structured dialogue lines, plain text, or SubRip subtitles. When requesting dialogue format, line numbers and timestamps are calculated relative to the start of the clip.

### Use cases

- Export clip subtitles in SRT format for video overlays and social sharing.
- Quote spoken statements verbatim with corresponding speaker attribution labels.
- Display synchronized audio text transcripts inside media player widgets.
- Extract spoken text snippets from specific podcast clips for keyword indexing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-clip-transcript" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Clip id. |
| `format` | string | No | Output format: dialogue (speaker-attributed JSON lines, the shape described here), text (Speaker: text lines), or srt (SubRip). The text and srt bodies are not the lines shape. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "749de729e9e578fbad19279fb7783832e0a04cc5b6487062b65cd045d4598336",
      "capability": "podcasts/clip/transcript",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "avatltIUapL",
      "feedbackToken": "v1.WyI3NDlkZTcyOWU5ZTU3OGZiYWQxOTI3OWZiNzc4MzgzMmUwYTA0Y2M1YjY0ODcwNjJiNjVjZDA0NWQ0NTk4MzM2IiwicGFydGljbGUiLCJwb2RjYXN0cy9jbGlwL3RyYW5zY3JpcHQiLDE3OTcxODA5MT...",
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
      "providerRequestId": "ddd343dd-6695-42e5-93f2-9220226c7df7"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | A list containing the execution results and metadata for the requested clip transcript operation. |
| `alexandria[].alexandriaId` | A unique 64-character hexadecimal identifier assigned to this transcript retrieval operation. |
| `alexandria[].capability` | The specific service capability that processed the call, in this case 'podcasts/clip/transcript'. |
| `alexandria[].error.code` | A short machine-readable string identifying the error type, such as 'not_found'. |
| `alexandria[].error.message` | A human-readable explanation describing why the requested clip could not be located. |
| `alexandria[].error.status` | The HTTP status code representing the error outcome, such as 404. |
| `alexandria[].provider` | The name of the upstream service provider handling the request. |
| `alexandria[].providerRequestId` | A UUID identifying the specific transaction within the upstream provider's systems. |
| `creditsCost` | The numeric balance cost deducted for executing this request. |

### Notes

- Valid values for the optional 'format' parameter are 'dialogue' (default structured JSON), 'text' (plain text with speaker names), and 'srt' (SubRip subtitles).
- Clip IDs must be valid identifiers retrieved from clip listing endpoints like [particle/podcasts-episode-clips](/apis/particle/podcasts-episode-clips) or [particle/podcasts-clips](/apis/particle/podcasts-clips).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-clip-transcript.json`](../../../catalog/models/particle/podcasts-clip-transcript.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-clip-transcript
