# Particle Entities Search API: pricing, parameters and code examples

`particle/entities-search` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Use to turn what someone typed into a specific person, company or entity and its slug, before asking what was said about it with podcasts/mentions or filtering episodes by it.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/entities-search", "q": "Lakers"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/entities-search', {'q': 'Lakers'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/entities-search", {
  "q": "Lakers"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/entities-search", sandbase.Params{
	"q": "Lakers",
})
```

Same call via the path form: `POST /v1/api/particle/entities-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string | yes | A name, partial name, nickname, stock ticker, @handle or website domain: sam altman, coca cola, AAPL, @sama, apple.com.  |
| `type` | string |  | Restrict to one kind. Omit to search people, companies and knowledge-graph entities together.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |

## Details

Particle Entities Search resolves text queries into structured records for people, companies, and knowledge graph entities. It requires a search query string such as a name, domain, or handle, and can optionally be restricted by entity type. Each match includes identification metadata, match confidence, and aggregate mention counts across news and podcasts.

### Use cases

- Resolve user input strings into standardized entity slugs before querying podcast episode mentions.
- Disambiguate sports teams, organizations, or public figures that share similar names.
- Retrieve media visibility counts for an organization across news articles and podcast episodes.
- Look up canonical identifiers and Wikipedia links for named entities based on freeform text queries.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/entities-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"q": "Lakers"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `q` | string | Yes | A name, partial name, nickname, stock ticker, @handle or website domain: sam altman, coca cola, AAPL, @sama, apple.com. |
| `type` | string | No | Restrict to one kind. Omit to search people, companies and knowledge-graph entities together. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "r.4gfFCT",
  "data": [
    {
      "knowledge_graph_entity": {
        "description": "Basketball team",
        "id": "44RuOC7Jq8V",
        "image_url": "https://thumb.wikimedia.org/wikipedia/commons/thumb/3/3c/Los_Angeles_Lakers_logo.svg/960px-Los_Angeles_Lakers_logo.svg.png?utm_source=commons.wikimedia.org&u...",
        "name": "Los Angeles Lakers",
        "slug": "los-angeles-lakers",
        "wikipedia_url": "https://en.wikipedia.org/wiki/Los_Angeles_Lakers"
      },
      "match_quality": "exact",
      "mentions": {
        "news_articles": 171313,
        "podcast_episodes": 77072
      },
      "type": "knowledge_graph_entity"
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | An opaque string used to retrieve the next page of results. |
| `has_more` | A boolean indicating whether additional matching entities are available. |
| `data[].type` | The classification of the entity, such as "knowledge_graph_entity", "person", or "company". |
| `data[].match_quality` | The confidence level of the search match, such as "exact" or "strong". |
| `data[].mentions.news_articles` | The total number of news articles mentioning this entity. |
| `data[].mentions.podcast_episodes` | The total number of podcast episodes mentioning this entity. |
| `data[].knowledge_graph_entity.id` | The unique identifier string assigned to the knowledge graph entity. |
| `data[].knowledge_graph_entity.name` | The official or common display name of the entity. |
| `data[].knowledge_graph_entity.slug` | A URL-friendly string identifier used in downstream queries for this entity. |
| `data[].knowledge_graph_entity.wikipedia_url` | The full Wikipedia web address associated with the entity, if available. |

### Notes

- The search query `q` accepts plain names, nicknames, stock tickers, domain names, or social media handles like `@sama`.
- Pagination uses the opaque `cursor` string; pass this token back while keeping identical search parameters to fetch the next page.
- The entity details object appears under `knowledge_graph_entity`, `person`, or `company` depending on the returned `type`.
- Once an entity slug is obtained, query [particle/entities-mentions](/apis/particle/entities-mentions) or [particle/podcasts-mentions](/apis/particle/podcasts-mentions) to inspect coverage.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/entities-search.json`](../../../catalog/models/particle/entities-search.json) · Store page: https://www.sandbase.ai/model/particle/entities-search
