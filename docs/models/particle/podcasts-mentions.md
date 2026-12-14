# Particle Podcasts Mentions API: pricing, parameters and code examples

`particle/podcasts-mentions` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.03 per call · **Modes:** sync

Use for every line of dialogue about one person or company across podcasts: the read-everything-about-X call.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-mentions"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-mentions', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-mentions", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-mentions", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/particle/podcasts-mentions` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `role` | string |  | Constrain how the entity participates.  |
| `sort` | string |  | recency (default), popularity of the parent show, or favorites.  |
| `limit` | number |  | Episodes per page; each episode's full set of windows arrives in one page.  |
| `since` | string |  | Only episodes published after this date.  |
| `until` | string |  | Only episodes published before this date.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `language` | string |  | ISO 639-1 language code, for example en or fr. Matches the primary subtag, so fr covers fr-CA.  |
| `entity_id` | string |  | Entity slug (sam-altman) or id. A person slug also resolves; a person without a linked entity falls back to name matching.  |
| `company_id` | string |  | Company slug, domain or id; resolves to its linked entity or falls back to name matching.  |
| `episode_id` | string |  | Only mentions inside one episode.  |
| `podcast_id` | string |  | Only mentions inside one show.  |
| `include_ads` | boolean |  | Include mentions inside ad reads, which are excluded by default.  |
| `publisher_id` | string |  | Only mentions on one publisher's shows, by slug or id.  |
| `context_lines` | number |  | Surrounding dialogue lines around each mention.  |

## Details

Under data, one row per episode with every mention window in it, newest episode first, mention lines flagged is_mention. Beside data the body carries the resolved entity, or person and company blocks and matched_by when matched by name.

### When to use

Use for every line of dialogue about one person or company across podcasts: the read-everything-about-X call. Resolve the subject with entities/search first. For dialogue by topic or exact phrase use podcasts/episodes/search.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-mentions" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `entity_id` | string | No | Entity slug (sam-altman) or id. A person slug also resolves; a person without a linked entity falls back to name matching. |
| `company_id` | string | No | Company slug, domain or id; resolves to its linked entity or falls back to name matching. |
| `podcast_id` | string | No | Only mentions inside one show. |
| `publisher_id` | string | No | Only mentions on one publisher's shows, by slug or id. |
| `episode_id` | string | No | Only mentions inside one episode. |
| `role` | string | No | Constrain how the entity participates. |
| `sort` | string | No | recency (default), popularity of the parent show, or favorites. |
| `include_ads` | boolean | No | Include mentions inside ad reads, which are excluded by default. |
| `language` | string | No | ISO 639-1 language code, for example en or fr. Matches the primary subtag, so fr covers fr-CA. |
| `since` | string | No | Only episodes published after this date. |
| `until` | string | No | Only episodes published before this date. |
| `context_lines` | number | No | Surrounding dialogue lines around each mention. |
| `limit` | number | No | Episodes per page; each episode's full set of windows arrives in one page. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "episode": {},
      "mention_count": 0,
      "mention_variants": [],
      "windows": [],
      "truncated": false
    }
  ]
}
```

### Notes

- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-mentions.json`](../../../catalog/models/particle/podcasts-mentions.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-mentions
