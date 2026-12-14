# Particle Podcasts Episode Related API: pricing, parameters and code examples

`particle/podcasts-episode-related` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.03 per call · **Modes:** sync

Use for who else covered this: the same story or subject on other shows, optionally within a week of the episode.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-episode-related", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-episode-related', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-episode-related", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-episode-related", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-episode-related` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Episode slug or id: episode.id on a search match, or id on an episode list row. A podcast slug is not an episode id.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `include` | string |  | Pass basis to attach the signals behind each match: content similarity, shared entities, topics, news story, guests, and days apart.  |
| `same_podcast` | boolean |  | Admit episodes of the same show. Off by default: a show's own episodes are its episode list.  |
| `published_within_days` | number |  | Only episodes published within this many days of the query episode, either side. A short window (7 to 30) answers who else covered this story.  |

## Details

Episodes from other shows covering the same story or subject, best first, each with a calibrated score and band. Empty when the episode has no embedded content yet.

### When to use

Use for who else covered this: the same story or subject on other shows, optionally within a week of the episode.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-episode-related" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Episode slug or id: episode.id on a search match, or id on an episode list row. A podcast slug is not an episode id. |
| `same_podcast` | boolean | No | Admit episodes of the same show. Off by default: a show's own episodes are its episode list. |
| `published_within_days` | number | No | Only episodes published within this many days of the query episode, either side. A short window (7 to 30) answers who else covered this story. |
| `include` | string | No | Pass basis to attach the signals behind each match: content similarity, shared entities, topics, news story, guests, and days apart. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "episode": {},
      "score": 0,
      "band": "<band>",
      "basis": {}
    }
  ]
}
```

### Notes

- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-episode-related.json`](../../../catalog/models/particle/podcasts-episode-related.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-episode-related
