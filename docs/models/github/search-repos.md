# GitHub Search Repos API: pricing, parameters and code examples

`github/search-repos` · data API · GitHub · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Search public GitHub repositories with GitHub's search syntax (free text plus qualifiers such as language:rust, stars:>1000, topic:llm, org:firecrawl, created:>2025-01-01), sorted by best match, stars, forks,…

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "github/search-repos", "query": "firecrawl"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('github/search-repos', {'query': 'firecrawl'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("github/search-repos", {
  "query": "firecrawl"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "github/search-repos", sandbase.Params{
	"query": "firecrawl",
})
```

Same call via the path form: `POST /v1/api/github/search-repos` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | Page.  |
| `sort` | string |  | Sort.  |
| `order` | string |  | Order.  |
| `query` | string | yes | GitHub repository search query.  |
| `per_page` | number |  | Per page.  |

## Details

Search public GitHub repositories with GitHub's search syntax (free text plus qualifiers such as language:rust, stars:>1000, topic:llm, org:firecrawl, created:>2025-01-01), sorted by best match, stars, forks, help-wanted issues or last update. Returns one page of repository records with stars, forks and dates; total_count is GitHub's overall match count, capped at 1000 reachable results (page * per_page <= 1000). Keyless search is limited to 10 requests per minute per IP. A user:, org: or repo: qualifier naming an account or repository that does not exist or is not visible fails with not_found; any other query GitHub rejects (bad qualifier value, page beyond 1000 results) fails with invalid_input and GitHub's message.

### When to use

Search public GitHub repositories with GitHub's search syntax (free text plus qualifiers such as language:rust, stars:>1000, topic:llm, org:firecrawl, created:>2025-01-01), sorted by best match, stars, forks, help-wanted issues or last update. Returns one page of repository records with stars, forks and dates; total_count is GitHub's overall match count, capped at 1000 reachable results (page * per_page <= 1000). Keyless search is limited to 10 requests per minute per IP. A user:, org: or repo: qualifier naming an account or repository that does not exist or is not visible fails with not_found; any other query GitHub rejects (bad qualifier value, page beyond 1000 results) fails with invalid_input and GitHub's message.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/github/search-repos" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "firecrawl"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `order` | string | No | Order. |
| `page` | number | No | Page. |
| `per_page` | number | No | Per page. |
| `query` | string | Yes | GitHub repository search query. |
| `sort` | string | No | Sort. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 10,
  "has_next": true,
  "incomplete_results": false,
  "next_page": 2,
  "observed_at_ms": 1797128310067,
  "order": "desc",
  "page": 1,
  "per_page": 10,
  "query": "firecrawl",
  "repositories": [
    {
      "archived": false,
      "created_at": "2024-04-15T21:02:29Z",
      "default_branch": "main",
      "description": "Firecrawl is the knowledge infrastructure to make your agents smarter. It connects your agents to the web, and to Alexandria, our library of everything else.",
      "disabled": false,
      "forks": 11587,
      "full_name": "firecrawl/firecrawl",
      "has_discussions": true,
      "has_issues": true,
      "has_pages": false,
      "has_wiki": false,
      "homepage": "https://firecrawl.dev",
      "id": 787076358,
      "is_fork": false,
      "is_template": false,
      "language": "TypeScript",
      "license": {
        "key": "agpl-3.0",
        "name": "GNU Affero General Public License v3.0",
        "spdx_id": "AGPL-3.0",
        "url": "https://api.github.com/licenses/agpl-3.0"
      },
      "name": "firecrawl",
      "open_issues_and_prs": 926,
      "owner": {
        "avatar_url": "https://avatars.githubusercontent.com/u/135057108?v=4",
        "html_url": "https://github.com/firecrawl",
        "id": 135057108,
        "login": "firecrawl",
        "type": "Organization"
      },
      "parent_full_name": null,
      "pushed_at": "2026-12-13T00:34:56Z",
      "size_kb": 198143,
      "source_url": "https://github.com/firecrawl/firecrawl",
      "stars": 219796,
      "topics": [
        "ai"
      ],
      "updated_at": "2026-12-13T02:16:56Z",
      "visibility": "public",
      "watchers": null
    }
  ],
  "sort": "best_match",
  "source_url": "https://github.com/search?type=repositories&q=firecrawl",
  "total_count": 2995,
  "upstream_requests": 1
}
```

### Notes

- Data comes from GitHub through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/github/search-repos.json`](../../../catalog/models/github/search-repos.json) · Store page: https://www.sandbase.ai/model/github/search-repos
