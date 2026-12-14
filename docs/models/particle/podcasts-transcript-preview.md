# Particle Podcasts Transcript Preview API: pricing, parameters and code examples

`particle/podcasts-transcript-preview` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.03 per call · **Modes:** sync

Use to read what was being said at a timestamp, or the opening of an episode, at a fifth of the full transcript's price.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-transcript-preview", "id": "3YghED6frj1YbGrSP9GfGl"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-transcript-preview', {'id': '3YghED6frj1YbGrSP9GfGl'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-transcript-preview", {
  "id": "3YghED6frj1YbGrSP9GfGl"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-transcript-preview", sandbase.Params{
	"id": "3YghED6frj1YbGrSP9GfGl",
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

The Particle Podcasts Transcript Preview API returns a single dialogue segment from a podcast episode transcript at a designated timestamp or from the episode opening. It requires an episode identifier and accepts an optional timestamp in seconds and an output format parameter. For complete episode transcripts, query [particle/podcasts-transcript](/apis/particle/podcasts-transcript).

### Use cases

- Displaying the opening lines of an episode as a text preview in a podcast directory.
- Showing the active speaker and dialogue spoken at a listener's current audio playback position.
- Checking whether an ad read or sponsor disclosure occurs within a specific time segment.
- Exporting a short subtitle snippet around a timestamp using the srt format.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-transcript-preview" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "3YghED6frj1YbGrSP9GfGl"}'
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
  "duration_seconds": 1211.924897958,
  "episode_id": "3YghED6frj1YbGrSP9GfGl",
  "excerpt": true,
  "language": "en",
  "lines": [
    {
      "end_seconds": 3.714,
      "number": 1,
      "role": "ADVERTISER",
      "speaker": "speaker_0",
      "start_seconds": 0.091,
      "text": "Before the season even kicks off, soccer fans are already making predictions."
    }
  ],
  "segment_end_seconds": 38.001,
  "segment_id": "5F0m5Yl7vJq3sOKr2ohYAa",
  "segment_start_seconds": 0.091
}
```

### Response fields

| Field | Meaning |
|---|---|
| `duration_seconds` | Total duration of the complete podcast episode in seconds. |
| `episode_id` | Unique identifier of the episode. |
| `excerpt` | Boolean indicator that is true when the response contains only a segment excerpt rather than the full transcript. |
| `language` | Two-letter ISO language code of the transcription. |
| `segment_id` | Unique identifier of the returned episode segment. |
| `segment_start_seconds` | Timestamp in seconds marking the beginning of the returned segment. |
| `segment_end_seconds` | Timestamp in seconds marking the end of the returned segment. |
| `lines[].speaker` | Identifier or label assigned to the speaker for this line. |
| `lines[].role` | Categorical role assigned to the speaker, such as ADVERTISER. |
| `lines[].text` | The transcribed spoken text for the individual dialogue entry. |

### Notes

- If the `at` parameter is omitted, the API returns the opening segment; passing a timestamp outside episode boundaries clamps to the first or last segment.
- Supported `format` options are `dialogue` (speaker-attributed JSON lines), `text` (plain text speaker lines), and `srt` (SubRip format).
- Episode identifiers should come from episode searches or lists; podcast show slugs are not valid episode IDs.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-transcript-preview.json`](../../../catalog/models/particle/podcasts-transcript-preview.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-transcript-preview
