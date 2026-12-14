# Particle Podcasts Episodes Search API: pricing, parameters and code examples

`particle/podcasts-episodes-search` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.03 per call · **Modes:** sync

Use to find podcast episodes and conversations that discussed a topic, such as podcast conversations about AI agents, by searching what was said in the transcripts.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-episodes-search"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-episodes-search', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-episodes-search", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-episodes-search", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/particle/podcasts-episodes-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `role` | string |  | How the entity must relate to the episode: a speaking role, speaker for any speaking role, or mention for being talked about.  |
| `sort` | string |  | relevance (default) or recency.  |
| `type` | string |  | Only segments of this type.  |
| `limit` | number |  | Maximum records to return.  |
| `since` | string |  | Only segments from episodes published after this date.  |
| `until` | string |  | Only segments from episodes published on or before this date. A bare date covers the whole day.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `context` | number |  | Lines of surrounding dialogue around each matched line. Widen this instead of fetching the transcript.  |
| `language` | string |  | ISO 639-1 language code, for example en or fr. Matches the primary subtag, so fr covers fr-CA.  |
| `entity_id` | string |  | Restrict to episodes featuring this entity, by slug or id. Ranking still comes from the search terms.  |
| `company_id` | string |  | Restrict to episodes featuring this company, by slug, domain or id.  |
| `episode_id` | string |  | Restrict to one episode, by slug or id.  |
| `podcast_id` | string |  | Restrict to one show, by slug, id or Apple collection id.  |
| `entity_type` | string |  | Restrict to episodes that mention any entity of this category slug (company, school, book). Not combinable with role.  |
| `keyword_match` | string |  | How unquoted keyword terms apply: required filters to segments containing every term (and constrains a hybrid query to their intersection); ranked lets them only boost.  |
| `keyword_search` | string |  | Exact tokens or phrases to match in the transcript, ranked BM25. Use for tickers, drug names, product codes. Wrap a phrase in double quotes to require it contiguously.  |
| `semantic_search` | string |  | What was talked about, in your own words. Paraphrase-tolerant, so it finds dialogue that means this without containing these exact words. Describe a topic, not a name: for a person or company use entity_id or…  |

## Details

Matching transcript segments with compact episode records under data. Beside data the body carries the resolved entity or company block when one was passed, and a diagnostics block when nothing matched. Read episode.id and fetch podcasts/episode for the optional episode web URL or audio stream; search does not return those links.

### When to use

Use to find podcast episodes and conversations that discussed a topic, such as podcast conversations about AI agents, by searching what was said in the transcripts. This is the entry point: it returns ids the other podcast capabilities take. For every line about one person or company use podcasts/mentions instead.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-episodes-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `semantic_search` | string | No | What was talked about, in your own words. Paraphrase-tolerant, so it finds dialogue that means this without containing these exact words. Describe a topic, not a name: for a person or company use entity_id or podcasts/mentions. |
| `keyword_search` | string | No | Exact tokens or phrases to match in the transcript, ranked BM25. Use for tickers, drug names, product codes. Wrap a phrase in double quotes to require it contiguously. |
| `keyword_match` | string | No | How unquoted keyword terms apply: required filters to segments containing every term (and constrains a hybrid query to their intersection); ranked lets them only boost. |
| `entity_id` | string | No | Restrict to episodes featuring this entity, by slug or id. Ranking still comes from the search terms. |
| `entity_type` | string | No | Restrict to episodes that mention any entity of this category slug (company, school, book). Not combinable with role. |
| `company_id` | string | No | Restrict to episodes featuring this company, by slug, domain or id. |
| `episode_id` | string | No | Restrict to one episode, by slug or id. |
| `podcast_id` | string | No | Restrict to one show, by slug, id or Apple collection id. |
| `type` | string | No | Only segments of this type. |
| `role` | string | No | How the entity must relate to the episode: a speaking role, speaker for any speaking role, or mention for being talked about. |
| `language` | string | No | ISO 639-1 language code, for example en or fr. Matches the primary subtag, so fr covers fr-CA. |
| `since` | string | No | Only segments from episodes published after this date. |
| `until` | string | No | Only segments from episodes published on or before this date. A bare date covers the whole day. |
| `sort` | string | No | relevance (default) or recency. |
| `context` | number | No | Lines of surrounding dialogue around each matched line. Widen this instead of fetching the transcript. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "episode": {},
      "segment": {},
      "windows": [],
      "match": {},
      "clips": []
    }
  ]
}
```

### Notes

- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-episodes-search.json`](../../../catalog/models/particle/podcasts-episodes-search.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-episodes-search
