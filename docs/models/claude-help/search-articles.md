# Claude Help Center Search Articles API: pricing, parameters and code examples

`claude-help/search-articles` · data API · Claude Help Center · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To find the Claude Help Center article that answers a question about Claude plans and what they include, billing, seats, promotional or API credits, usage and length limits, rate limits, SSO and SCIM, privacy, Claude…

## Pricing

- **$0.01 per call** (USD)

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

Search Claude Help Center articles about Claude plans (Free, Pro, Max, Team, Enterprise), pricing and billing, usage limits and usage credits, accounts, connectors, Claude Code, Cowork and the API Console, through the help center's own search endpoint (GET /{locale}/search.json, the call the search page makes). Returns the top hits in Intercom's order with article id, title, a summary built from the matched passages, URL and last-updated time, plus per-collection hit counts. Intercom answers at most 10 hits per query and offers no further pages; narrow with `collection_id` (from list_collections or `collection_facets`).

### When to use

To find the Claude Help Center article that answers a question about Claude plans and what they include, billing, seats, promotional or API credits, usage and length limits, rate limits, SSO and SCIM, privacy, Claude Code, Cowork, connectors or the API Console. Pass a hit's `url` or `article_id` to get_article.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "collection_facets": [
    {
      "collection_id": "9387370",
      "count": 55
    }
  ],
  "collection_id": null,
  "count": 10,
  "locale": "en",
  "observed_at_ms": 1792694082327,
  "query": "usage limits",
  "results": [
    {
      "article_id": "14552983",
      "path": "/en/articles/14552983-models-usage-and-limits-in-claude-code",
      "rank": 1,
      "summary": "their context and usage limits… How usage is metered… Five habits that stretch your usage furthest",
      "title": "Models, usage, and limits in Claude Code",
      "updated_at": "2026-09-22T16:28:40Z",
      "url": "https://support.claude.com/en/articles/14552983-models-usage-and-limits-in-claude-code"
    }
  ],
  "source_url": "https://support.claude.com/en/search.json?q=usage+limits"
}
```

### Notes

- Data comes from Claude Help Center through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/claude-help/search-articles.json`](../../../catalog/models/claude-help/search-articles.json) · Store page: https://www.sandbase.ai/model/claude-help/search-articles
