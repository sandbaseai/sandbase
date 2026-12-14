# Particle Entities Topic API: pricing, parameters and code examples

`particle/entities-topic` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Use to place a topic in the taxonomy and see its neighbours.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/entities-topic", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/entities-topic', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/entities-topic", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/entities-topic", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/entities-topic` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Topic id, ancestry slug (technology/artificial-intelligence) or path hash.  |

## Details

One topic, returned directly, with its breadcrumb ancestors and its top direct children by prominence. Children are capped; entities/topics with parent_id pages beyond the cap.

### When to use

Use to place a topic in the taxonomy and see its neighbours. For the shows in it use podcasts/list with topic_id; for episodes, podcasts/episodes/list. This returns classification, not passages.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/entities-topic" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Topic id, ancestry slug (technology/artificial-intelligence) or path hash. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "id": "<id>",
  "slug": "<slug>",
  "name": "<name>",
  "ancestry": "<ancestry>",
  "ancestry_path": "<ancestry_path>",
  "episode_count": 0,
  "ancestors": [],
  "children": [],
  "total_children": 0
}
```

### Notes

- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/entities-topic.json`](../../../catalog/models/particle/entities-topic.json) · Store page: https://www.sandbase.ai/model/particle/entities-topic
