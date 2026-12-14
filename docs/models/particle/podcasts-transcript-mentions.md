# Particle Podcasts Transcript Mentions API: pricing, parameters and code examples

`particle/podcasts-transcript-mentions` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.03 per call · **Modes:** sync

Use to see exactly where and how a company, person or product was discussed within one episode, with the dialogue around each mention.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-transcript-mentions", "id": "3YghED6frj1YbGrSP9GfGl"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-transcript-mentions', {'id': '3YghED6frj1YbGrSP9GfGl'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-transcript-mentions", {
  "id": "3YghED6frj1YbGrSP9GfGl"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-transcript-mentions", sandbase.Params{
	"id": "3YghED6frj1YbGrSP9GfGl",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-transcript-mentions` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Episode slug or id: episode.id on a search match, or id on an episode list row. A podcast slug is not an episode id.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `entity_id` | string |  | Entity id or slug. Omit to return mentions of every entity in the episode.  |
| `context_lines` | number |  | Dialogue lines of context on each side of every mention line; adjacent windows merge.  |

## Details

The Particle Podcasts Transcript Mentions API returns dialogue segments and surrounding conversation where specific entities—such as people, organizations, or products—are spoken within a single podcast episode. It requires an episode identifier and optionally accepts an entity identifier to focus on a single subject, along with a configurable number of context lines around each mention. When the entity filter is omitted, the response groups mentions by all detected entities in the episode.

### Use cases

- Locate the exact timestamps and spoken dialogue when a specific competitor or executive is discussed in an episode.
- Display audio transcript excerpts with surrounding conversational context directly on episode summary pages.
- Analyze how hosts talk about featured public figures by inspecting matched entity name variants across their dialogue windows.
- Verify the context and sentiment of brand mentions inside an episode without parsing the entire raw transcript.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-transcript-mentions" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "3YghED6frj1YbGrSP9GfGl"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Episode slug or id: episode.id on a search match, or id on an episode list row. A podcast slug is not an episode id. |
| `entity_id` | string | No | Entity id or slug. Omit to return mentions of every entity in the episode. |
| `context_lines` | number | No | Dialogue lines of context on each side of every mention line; adjacent windows merge. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "r.4gfFCT",
  "entities": [
    {
      "entity": {
        "description": "German footballer",
        "id": "1GmOP1C2YQUnVc49lA",
        "image_url": "https://cdn.particle.pro/url/media/kge/g/11c1wqbf40/1ba25b3e0456b68369ab910b98c484b168fc4bfa8ef6e56a77b8fff31d6d91c3",
        "name": "Kai Havertz",
        "slug": "kai-havertz",
        "type": {
          "name": "Person",
          "slug": "person"
        },
        "wikipedia_url": "https://en.wikipedia.org/wiki/Kai_Havertz"
      },
      "mention_variants": [
        "Havertz"
      ],
      "mentions": [
        {
          "end_seconds": 119.54,
          "lines": [
            {
              "end_seconds": 101.481,
              "is_mention": false,
              "number": 32,
              "role": "HOST",
              "speaker": "James",
              "start_seconds": 99.999,
              "text": "really, really needed that."
            }
          ],
          "start_seconds": 99.999
        }
      ],
      "total_mention_count": 9
    }
  ],
  "episode_id": "3YghED6frj1YbGrSP9GfGl",
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `episode_id` | The unique identifier or slug of the podcast episode being analyzed. |
| `cursor` | An opaque pagination token to pass in subsequent requests to retrieve the next set of results. |
| `has_more` | A boolean indicating whether additional mention pages exist for this episode query. |
| `entities[].entity.name` | The canonical name of the person, company, or entity mentioned in the transcript. |
| `entities[].entity.type.name` | The classification category of the entity, such as Person or Organization. |
| `entities[].total_mention_count` | The total number of times this entity was mentioned across the entire episode. |
| `entities[].mentions[].start_seconds` | The timestamp in seconds marking the start of the surrounding dialogue window. |
| `entities[].mentions[].end_seconds` | The timestamp in seconds marking the end of the surrounding dialogue window. |
| `entities[].mentions[].lines[].is_mention` | A boolean flag indicating whether this specific line contains an entity mention rather than surrounding context. |
| `entities[].mentions[].lines[].matched_terms[]` | The exact spoken words or name variants matched in this line for the entity. |

### Notes

- The `id` parameter requires an episode ID or slug; podcast-level slugs are not valid.
- Use `context_lines` to define how many dialogue lines to return before and after a mention, with adjacent windows merging automatically.
- Pagination is handled via the `cursor` parameter; pass the same request filters along with the cursor to advance through results.
- To search for mentions across multiple episodes instead of within a single episode, use [particle/podcasts-mentions](/apis/particle/podcasts-mentions).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-transcript-mentions.json`](../../../catalog/models/particle/podcasts-transcript-mentions.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-transcript-mentions
