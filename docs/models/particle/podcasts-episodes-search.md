# Particle Podcasts Episodes Search API: pricing, parameters and code examples

`particle/podcasts-episodes-search` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.03 per call · **Modes:** sync

Use to find podcast episodes and conversations that discussed a topic, such as podcast conversations about AI agents, by searching what was said in the transcripts.

## Pricing

- **$0.03 per call** (USD)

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

The Particle Podcasts Episodes Search API searches spoken dialogue within podcast transcripts to return matching transcript segments alongside compact episode records. Requests require at least one search query parameter: either `semantic_search` for topic-based concepts or `keyword_search` for exact terms. Search results exclude direct media links, requiring callers to use the returned episode identifier with other endpoints to retrieve full audio or web URLs.

### Use cases

- Find podcast episodes where guests discuss specific concepts like artificial intelligence agents using natural language search.
- Track exact transcript mentions of technical ticker symbols, pharmaceutical drug names, or product codes.
- Filter topical conversations to specific shows, hosts, or guest appearances by pairing text queries with entity or company IDs.
- Collect episode IDs matching an industry topic to retrieve full episode details and audio streams.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "6b8eed45d1b0102eeb827add8532b04a718a2a817de114b9d7fb1e470521dfbb",
      "capability": "podcasts/episodes/search",
      "error": {
        "code": "missing_option",
        "message": "podcasts/episodes/search requires one of semantic_search or keyword_search.",
        "status": 400
      },
      "feedbackRef": "aYhtVEvr-l_",
      "feedbackToken": "v1.WyI2YjhlZWQ0NWQxYjAxMDJlZWI4MjdhZGQ4NTMyYjA0YTcxOGEyYTgxN2RlMTE0YjlkN2ZiMWU0NzA1MjFkZmJiIiwicGFydGljbGUiLCJwb2RjYXN0cy9lcGlzb2Rlcy9zZWFyY2giLDE3OTcxODA5MD...",
      "provider": "particle"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List containing the operation execution records and API response metadata. |
| `alexandria[].alexandriaId` | Unique string identifier for the execution record. |
| `alexandria[].capability` | The specific capability endpoint invoked, such as podcasts/episodes/search. |
| `alexandria[].error.code` | Short machine-readable error code identifying the validation or processing failure. |
| `alexandria[].error.message` | Human-readable explanation of why the search request failed validation. |
| `alexandria[].error.status` | HTTP status code associated with the execution error, such as 400. |
| `alexandria[].feedbackRef` | Reference token string used to track and report issues for this specific request. |
| `alexandria[].provider` | Name of the upstream service provider handling the query. |

### Notes

- Requests require at least one of `semantic_search` or `keyword_search`; omitting both results in a 400 error.
- Audio stream URLs and web links are not returned directly; use the resolved `episode.id` with [particle/podcasts-episode](/apis/particle/podcasts-episode) to fetch playback details.
- To track every spoken mention of a specific person or company rather than topic-ranked segments, use [particle/podcasts-mentions](/apis/particle/podcasts-mentions).
- Pagination is handled via an opaque `cursor` string, and page sizes can be limited up to the defined `limit` parameter.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-episodes-search.json`](../../../catalog/models/particle/podcasts-episodes-search.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-episodes-search
