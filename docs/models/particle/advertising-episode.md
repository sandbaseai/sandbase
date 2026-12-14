# Particle Advertising Episode API: pricing, parameters and code examples

`particle/advertising-episode` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use for exactly who advertised in one episode, with the offer and where in the episode the read sits.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-episode", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-episode', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-episode", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-episode", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/advertising-episode` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Episode slug or id.  |

## Details

The ad spots detected in the episode: sponsor, linked company, offer, read type and placement. Network promos are excluded.

### When to use

Use for exactly who advertised in one episode, with the offer and where in the episode the read sits.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-episode" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Episode slug or id. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "id": "<id>",
      "sponsor_name": "<sponsor_name>",
      "sponsor_url": "<sponsor_url>",
      "company": {},
      "product": "<product>",
      "offer_description": "<offer_description>",
      "read_type": "<read_type>",
      "placement_type": "<placement_type>",
      "start_seconds": 0,
      "end_seconds": 0,
      "duration_seconds": 0,
      "podcast": {},
      "created_at": "<created_at>"
    }
  ]
}
```

### Notes

- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-episode.json`](../../../catalog/models/particle/advertising-episode.json) · Store page: https://www.sandbase.ai/model/particle/advertising-episode
