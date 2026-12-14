# Claude Help Center Search Articles API: pricing, parameters and code examples

`claude-help/search-articles` · data API · Claude Help Center · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To find the Claude Help Center article that answers a question about Claude plans and what they include, billing, seats, promotional or API credits, usage and length limits, rate limits, SSO and SCIM, privacy, Claude…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "claude-help/search-articles", "query": "usage limits"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('claude-help/search-articles', {'query': 'usage limits'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("claude-help/search-articles", {
  "query": "usage limits"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "claude-help/search-articles", sandbase.Params{
	"query": "usage limits",
})
```

Same call via the path form: `POST /v1/api/claude-help/search-articles` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Maximum hits, 1-10. Defaults to 10.  |
| `query` | string | yes | Search text, e.g. `usage limits`.  |
| `locale` | string |  | Help center locale as it appears in URLs. Defaults to `en`.  |
| `collection_id` | string |  | Only hits inside this collection (and its subcollections), e.g. `5370014` for Claude API and Console. Pattern: ^[0-9]{1,20}$.  |

## Details

The Claude Help Center Search Articles API queries public support documentation across Claude plans, billing, account management, limits, and developer tools. It returns ranked search results with article summaries, direct links, and hit counts grouped by collection. The endpoint accepts a plain-text search query, along with optional filters for collection ID, locale, and hit limit.

### Use cases

- Locate official guidance on rate limits, session caps, and length restrictions for Claude models.
- Retrieve relevant support documentation URLs for user billing, invoicing, and subscription management queries.
- Find setup and troubleshooting articles for Claude Code, Cowork, connectors, or the API Console.
- Direct users to security, SSO, and SCIM configuration documentation using targeted keyword searches.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/claude-help/search-articles" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "usage limits"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `collection_id` | string | No | Only hits inside this collection (and its subcollections), e.g. `5370014` for Claude API and Console. Pattern: ^[0-9]{1,20}$. |
| `limit` | number | No | Maximum hits, 1-10. Defaults to 10. |
| `locale` | string | No | Help center locale as it appears in URLs. Defaults to `en`. |
| `query` | string | Yes | Search text, e.g. `usage limits`. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "collection_facets": [
    {
      "collection_id": "9387370",
      "count": 70
    }
  ],
  "collection_id": null,
  "count": 10,
  "locale": "en",
  "observed_at_ms": 1797168219990,
  "query": "usage limits",
  "results": [
    {
      "article_id": "14552983",
      "path": "/en/articles/14552983-models-usage-and-limits-in-claude-code",
      "rank": 1,
      "summary": "their context and usage limits… How usage is metered… Five habits that stretch your usage furthest",
      "title": "Models, usage, and limits in Claude Code",
      "updated_at": "2026-12-10T21:57:43Z",
      "url": "https://support.claude.com/en/articles/14552983-models-usage-and-limits-in-claude-code"
    }
  ],
  "source_url": "https://support.claude.com/en/search.json?q=usage+limits"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `collection_facets[]` | List of top-level collections matching the search query along with their associated match counts. |
| `collection_facets[].collection_id` | Unique numeric identifier for a support collection as a string. |
| `collection_facets[].count` | Total number of matching articles found within the collection. |
| `results[]` | Ranked list of help center articles matching the search criteria. |
| `results[].article_id` | Unique numeric identifier for the support article as a string. |
| `results[].title` | Headline title of the help center article. |
| `results[].summary` | Text excerpt from the article highlighting the matched query terms. |
| `results[].url` | Full canonical web URL to the published help article. |
| `results[].updated_at` | Timestamp indicating when the article was last updated, formatted in ISO 8601 UTC. |
| `results[].rank` | Numerical search relevance position of the article, starting at 1. |

### Notes

- The API returns a maximum of 10 results per query and does not support pagination offsets or cursors.
- To narrow broad search results, pass a `collection_id` obtained from `collection_facets` or via [claude-help/list-collections](/apis/claude-help/list-collections).
- Article contents can be retrieved in full by passing the `article_id` or `url` to [claude-help/get-article](/apis/claude-help/get-article).
- Data comes from Claude Help Center and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/claude-help/search-articles.json`](../../../catalog/models/claude-help/search-articles.json) · Store page: https://www.sandbase.ai/model/claude-help/search-articles
