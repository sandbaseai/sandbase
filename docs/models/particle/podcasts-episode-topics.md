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
  -d '{"model": "particle/podcasts-episode-topics", "id": "3YghED6frj1YbGrSP9GfGl"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-episode-topics', {'id': '3YghED6frj1YbGrSP9GfGl'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-episode-topics", {
  "id": "3YghED6frj1YbGrSP9GfGl"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-episode-topics", sandbase.Params{
	"id": "3YghED6frj1YbGrSP9GfGl",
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

The Particle Podcasts Episode Topics API returns taxonomy topics assigned to a specific podcast episode, including category hierarchy and unique identifiers. It requires an episode ID or slug as an input parameter. Optional parameters allow pagination using a record limit and cursor.

### Use cases

- Tag and classify podcast episodes automatically by subject matter in a content management system.
- Extract topic IDs to filter related content in [particle/podcasts-episodes-list](/apis/particle/podcasts-episodes-list).
- Display hierarchical category breadcrumbs on an episode details page.
- Analyze common thematic categories discussed across specific podcast episodes.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-episode-topics" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "3YghED6frj1YbGrSP9GfGl"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Episode slug or id: episode.id on a search match, or id on an episode list row. A podcast slug is not an episode id. |
| `limit` | number | No | Maximum records to return. Omit for all of them. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "ancestry": "Media > Sports media",
      "ancestry_path": "cbYxV4FmcYzPX5s",
      "id": "1A0EgxKI8gZ2PM",
      "name": "Football commentary",
      "slug": "media/sports-media/football-commentary"
    }
  ],
  "has_more": false
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data` | A list of taxonomy topic records assigned to the specified podcast episode. |
| `data[].ancestry` | Human-readable parent category hierarchy delimited by ' > '. |
| `data[].ancestry_path` | Opaque identifier path representing the ancestral category tree. |
| `data[].id` | Unique alphanumeric identifier for the topic taxonomy node. |
| `data[].name` | Display name of the assigned topic. |
| `data[].slug` | URL-friendly path string representing the full topic hierarchy. |
| `has_more` | Boolean indicating whether additional topic records are available on subsequent pages. |

### Notes

- The 'id' parameter must be an episode ID or slug (such as an 'id' from [particle/podcasts-episodes-search](/apis/particle/podcasts-episodes-search)); podcast show slugs are not accepted.
- Omit the 'limit' parameter to return all assigned topics in a single response.
- Paginate large result sets by supplying the opaque 'cursor' string along with matching filter parameters.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-episode-topics.json`](../../../catalog/models/particle/podcasts-episode-topics.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-episode-topics
