# Particle Podcasts Segment Transcript API: pricing, parameters and code examples

`particle/podcasts-segment-transcript` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.03 per call · **Modes:** sync

Use to read the words of one segment in full and in order, at the price of a segment rather than an episode.

## Pricing

- **$0.03 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-segment-transcript", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-segment-transcript', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-segment-transcript", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-segment-transcript", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-segment-transcript` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Segment id.  |
| `format` | string |  | Output format: dialogue (speaker-attributed JSON lines, the shape described here), text (Speaker: text lines), or srt (SubRip). The text and srt bodies are not the lines shape.  |

## Details

This API returns the complete spoken transcript for a specific podcast segment. Requests require a segment ID and accept an optional format parameter to deliver the content as dialogue JSON, plain text, or SubRip subtitles. In dialogue format, transcript lines are indexed from 1 with timestamps measured relative to the start of the segment.

### Use cases

- Generate synchronized SubRip (srt) subtitle files for a specific podcast segment.
- Display speaker-attributed dialogue beside a standalone segment audio player.
- Analyze the verbatim text of an excerpt without fetching the full episode transcript.
- Index conversational text from targeted podcast highlights for search and entity extraction.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-segment-transcript" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Segment id. |
| `format` | string | No | Output format: dialogue (speaker-attributed JSON lines, the shape described here), text (Speaker: text lines), or srt (SubRip). The text and srt bodies are not the lines shape. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "cf11dc503e1e04e559b1158ecd4434e45d597904cf644b902bd57b1a0ed28d80",
      "capability": "podcasts/segment/transcript",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "aM7VhzYzqY8",
      "feedbackToken": "v1.WyJjZjExZGM1MDNlMWUwNGU1NTliMTE1OGVjZDQ0MzRlNDVkNTk3OTA0Y2Y2NDRiOTAyYmQ1N2IxYTBlZDI4ZDgwIiwicGFydGljbGUiLCJwb2RjYXN0cy9zZWdtZW50L3RyYW5zY3JpcHQiLDE3OTcxOD...",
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
      "providerRequestId": "26bd7a11-a7cb-460c-960a-8a45e39be163"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List containing the query execution results or error details for the requested transcript. |
| `alexandria[].alexandriaId` | Unique hex identifier for the request record. |
| `alexandria[].capability` | The specific capability called, such as podcasts/segment/transcript. |
| `alexandria[].error.code` | Machine-readable error classification string, such as not_found. |
| `alexandria[].error.message` | Explanation describing why the transcript lookup failed. |
| `alexandria[].error.status` | HTTP status code corresponding to the error, such as 404. |
| `alexandria[].feedbackRef` | Reference key used to track the request in diagnostic reporting. |
| `alexandria[].provider` | Identifier of the data service that processed the request. |
| `alexandria[].providerRequestId` | UUID assigned to track the execution on the service provider. |

### Notes

- Supported format values are dialogue (structured JSON with speaker labels and segment-relative timestamps), text (Speaker: text string lines), and srt (standard SubRip subtitle blocks).
- Segment IDs must be gathered in advance from APIs such as [particle/podcasts-segment](/apis/particle/podcasts-segment) or [particle/podcasts-segments](/apis/particle/podcasts-segments).
- If an invalid or non-existent segment ID is submitted, the API returns a 404 status inside an error object rather than transcript lines.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-segment-transcript.json`](../../../catalog/models/particle/podcasts-segment-transcript.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-segment-transcript
