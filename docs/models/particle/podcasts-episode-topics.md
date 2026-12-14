# Particle Podcasts Episode Topics API: pricing, parameters and code examples

`particle/podcasts-episode-topics` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.03 per call · **Modes:** sync

Use to classify an episode by subject area, or to pick up a topic_id for filtering shows and episodes.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-episode-topics", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-episode-topics', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-episode-topics", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-episode-topics", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-episode-topics` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Episode slug or id: episode.id on a search match, or id on an episode list row. A podcast slug is not an episode id.  |
| `limit` | number |  | Maximum records to return. Omit for all of them.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |

## Details

The taxonomy topics the episode is classified under. All of them when limit is omitted.

### When to use

Use to classify an episode by subject area, or to pick up a topic_id for filtering shows and episodes.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-episode-topics" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Episode slug or id: episode.id on a search match, or id on an episode list row. A podcast slug is not an episode id. |
| `limit` | number | No | Maximum records to return. Omit for all of them. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "id": "<id>",
      "slug": "<slug>",
      "name": "<name>",
      "ancestry": "<ancestry>",
      "ancestry_path": "<ancestry_path>",
      "episode_count": 0
    }
  ]
}
```

### Notes

- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-episode-topics.json`](../../../catalog/models/particle/podcasts-episode-topics.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-episode-topics
