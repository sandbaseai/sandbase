# Particle Podcasts Clip API: pricing, parameters and code examples

`particle/podcasts-clip` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.03 per call · **Modes:** sync

Use when a segment needs to be cited as a playable range rather than as text.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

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

One clip, returned directly: a bounded highlight of an episode with its audio range, kind, engagement score and speaker.

### When to use

Use when a segment needs to be cited as a playable range rather than as text. For its words call podcasts/clip/transcript.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "id": "<id>",
  "title": "<title>",
  "description": "<description>",
  "type": "<type>",
  "engagement_score": 0,
  "intro_statement": "<intro_statement>",
  "start_seconds": 0,
  "end_seconds": 0,
  "duration_seconds": 0,
  "audio_url": "<audio_url>",
  "episode": {},
  "segment": {},
  "speaker": {}
}
```

### Notes

- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-clip.json`](../../../catalog/models/particle/podcasts-clip.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-clip
