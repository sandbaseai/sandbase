# Particle Podcasts Transcript API: pricing, parameters and code examples

`particle/podcasts-transcript` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.03 per call · **Modes:** sync

Use to read a whole episode rather than the excerpt a search returned.

## Pricing

- **$0.03 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-transcript", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-transcript', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-transcript", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-transcript", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-transcript` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Episode slug or id: episode.id on a search match, or id on an episode list row. A podcast slug is not an episode id.  |
| `end` | number |  | Clip to lines ending by this offset in seconds.  |
| `start` | number |  | Clip to lines starting at this offset in seconds.  |
| `format` | string |  | Output format: dialogue (speaker-attributed JSON lines, the shape described here), text (Speaker: text lines), or srt (SubRip). The text and srt bodies are not the lines shape.  |
| `speaker` | string |  | Only lines from this speaker: a full or partial name, case-insensitive, or an entity id or slug.  |

## Details

The Particle Podcasts Transcript API retrieves the full dialogue or raw transcript for a specific podcast episode. It requires an episode ID or slug and supports filtering by speaker name and time offsets. Depending on the requested format, it returns structured, speaker-labeled JSON lines, plain text, or SRT subtitle data.

### Use cases

- Reading the full spoken conversation of an episode identified via search.
- Exporting timestamped SRT subtitle files for video or podcast playback synchronization.
- Extracting dialogue spoken exclusively by a single guest or host using the speaker filter.
- Analyzing specific episode segments by clipping transcripts to start and end second offsets.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-transcript" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Episode slug or id: episode.id on a search match, or id on an episode list row. A podcast slug is not an episode id. |
| `format` | string | No | Output format: dialogue (speaker-attributed JSON lines, the shape described here), text (Speaker: text lines), or srt (SubRip). The text and srt bodies are not the lines shape. |
| `speaker` | string | No | Only lines from this speaker: a full or partial name, case-insensitive, or an entity id or slug. |
| `start` | number | No | Clip to lines starting at this offset in seconds. |
| `end` | number | No | Clip to lines ending by this offset in seconds. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "17e55bc90502c6a4b3443faba013bb3935680c2c648f7d54d2d92ef4d4314665",
      "capability": "podcasts/transcript",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "aNmFTxgPYjH",
      "feedbackToken": "v1.WyIxN2U1NWJjOTA1MDJjNmE0YjM0NDNmYWJhMDEzYmIzOTM1NjgwYzJjNjQ4ZjdkNTRkMmQ5MmVmNGQ0MzE0NjY1IiwicGFydGljbGUiLCJwb2RjYXN0cy90cmFuc2NyaXB0IiwxNzk3MTgwOTA0XQ.pxN...",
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
      "providerRequestId": "17e72456-9cb8-4df1-8d25-507b1635f6bd"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List containing the response status, execution metadata, and payload details for the transcript query. |
| `alexandria[].alexandriaId` | Unique internal identifier assigned to this query execution. |
| `alexandria[].capability` | Name of the requested API capability, which is 'podcasts/transcript'. |
| `alexandria[].error.code` | Machine-readable error string, such as 'not_found', returned when the requested episode is missing. |
| `alexandria[].error.message` | Human-readable description explaining why the request failed. |
| `alexandria[].error.status` | HTTP status code corresponding to the error, such as 404. |
| `alexandria[].feedbackRef` | Alphanumeric reference key used to submit feedback about this specific request. |
| `alexandria[].provider` | Identifier of the data provider fulfilling the request, such as 'particle'. |
| `alexandria[].providerRequestId` | UUID assigned by the upstream provider for tracing the request. |

### Notes

- The 'id' parameter must be an episode ID or slug (often retrieved from [particle/podcasts-episodes-search](/apis/particle/podcasts-episodes-search)), not a top-level podcast show slug.
- The 'format' parameter accepts 'dialogue' for speaker-attributed JSON lines, 'text' for plain speaker lines, and 'srt' for SubRip subtitle format.
- Time filters ('start' and 'end') accept offsets defined in seconds to clip the returned transcript to a specific window.
- If you only need a brief preview rather than the entire episode, use [particle/podcasts-transcript-preview](/apis/particle/podcasts-transcript-preview).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-transcript.json`](../../../catalog/models/particle/podcasts-transcript.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-transcript
