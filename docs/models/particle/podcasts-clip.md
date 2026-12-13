# Particle Podcasts Clip API: pricing, parameters and code examples

`particle/podcasts-clip` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.03 per call · **Modes:** sync

Use when a segment needs to be cited as a playable range rather than as text.

## Pricing

- **$0.03 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-clip", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-clip', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-clip", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-clip", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-clip` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Clip id, from a search match's clips or a clip list.  |

## Details

The Particle Podcasts Clip API retrieves metadata for an individual podcast clip using its identifier. It provides a bounded highlight of an episode along with its playable audio range, classification kind, engagement score, and speaker details. To obtain the spoken words for the segment instead of its bounds, query the clip transcript endpoint.

### Use cases

- Embed a specific playable highlight range of an episode in an audio player widget.
- Sort and rank podcast highlights by engagement score within an editorial curation feed.
- Filter audio clips based on the identified speaker and clip classification kind.
- Cite an audio excerpt directly with start and end timestamps rather than raw transcript text.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-clip" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Clip id, from a search match's clips or a clip list. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "4b68c13bd40f2e2ccb72ef8e63f4f8fc095a52379a2bdc7c571ca926b987324e",
      "capability": "podcasts/clip",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "aU1DEKsiXEN",
      "feedbackToken": "v1.WyI0YjY4YzEzYmQ0MGYyZTJjY2I3MmVmOGU2M2Y0ZjhmYzA5NWE1MjM3OWEyYmRjN2M1NzFjYTkyNmI5ODczMjRlIiwicGFydGljbGUiLCJwb2RjYXN0cy9jbGlwIiwxNzk3MTgwOTA5XQ.oi87M0_bgZt...",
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
      "providerRequestId": "7c0b99b7-178a-45aa-aa19-a7c59690a7d0"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria` | The list of response payloads returned by the service for the requested operation. |
| `alexandria[].alexandriaId` | The unique hex-encoded tracking identifier for the execution record. |
| `alexandria[].capability` | The capability or endpoint that handled the request, here podcasts/clip. |
| `alexandria[].provider` | The upstream provider name associated with the data response. |
| `alexandria[].providerRequestId` | The UUID tracking the execution on the provider's infrastructure. |
| `alexandria[].error.code` | The error machine code, such as not_found when an ID does not match any record. |
| `alexandria[].error.status` | The numeric HTTP status code associated with the error condition. |
| `alexandria[].error.message` | A human-readable explanation of why the clip request failed. |

### Notes

- Requires a valid clip `id` string, which can be acquired from [particle/podcasts-episode-clips](/apis/particle/podcasts-episode-clips) or search match clip lists.
- This endpoint returns audio bounds and metadata; to fetch the textual dialogue for the clip, use [particle/podcasts-clip-transcript](/apis/particle/podcasts-clip-transcript).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-clip.json`](../../../catalog/models/particle/podcasts-clip.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-clip
