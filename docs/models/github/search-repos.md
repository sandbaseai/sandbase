# GitHub Search Repos API: pricing, parameters and code examples

`github/search-repos` · data API · GitHub · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Search public GitHub repositories with GitHub's search syntax (free text plus qualifiers such as language:rust, stars:>1000, topic:llm, org:firecrawl, created:>2025-01-01), sorted by best match, stars, forks,…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "github/search-repos", "query": "language:go stars:>10000"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('github/search-repos', {'query': 'language:go stars:>10000'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("github/search-repos", {
  "query": "language:go stars:>10000"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "github/search-repos", sandbase.Params{
	"query": "language:go stars:>10000",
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

Searches public GitHub repositories matching standard GitHub search queries, returning a paginated list of repository metadata, owner details, and engagement counts. It requires a search query string and accepts optional pagination and sorting parameters. Each result includes repository health indicators, licensing, star counts, fork counts, and topic tags.

### Use cases

- Discover open-source libraries within a specific programming language exceeding a minimum star threshold.
- Track recently updated repositories within a particular organization or technical topic.
- Identify popular templates and boilerplate projects for software development tooling.
- Monitor active community repositories with open issues or discussions for ecosystem research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/github/search-repos" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "language:go stars:>10000"}'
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
  "observed_at_ms": 1797184403465,
  "order": "desc",
  "page": 1,
  "per_page": 10,
  "query": "language:go stars:>10000",
  "repositories": [
    {
      "archived": false,
      "created_at": "2014-07-06T13:42:15Z",
      "default_branch": "main",
      "description": "A curated list of awesome Go frameworks, libraries and software",
      "disabled": false,
      "forks": 13882,
      "full_name": "avelino/awesome-go",
      "has_discussions": true,
      "has_issues": true,
      "has_pages": true,
      "has_wiki": false,
      "homepage": "https://awesome-go.com",
      "id": 21540759,
      "is_fork": false,
      "is_template": false,
      "language": "Go",
      "license": {
        "key": "mit",
        "name": "MIT License",
        "spdx_id": "MIT",
        "url": "https://api.github.com/licenses/mit"
      },
      "name": "awesome-go",
      "open_issues_and_prs": 98,
      "owner": {
        "avatar_url": "https://avatars.githubusercontent.com/u/31996?v=4",
        "html_url": "https://github.com/avelino",
        "id": 31996,
        "login": "avelino",
        "type": "User"
      },
      "parent_full_name": null,
      "pushed_at": "2026-12-13T12:27:56Z",
      "size_kb": 13582,
      "source_url": "https://github.com/avelino/awesome-go",
      "stars": 199374,
      "topics": [
        "awesome"
      ],
      "updated_at": "2026-12-13T17:52:46Z",
      "visibility": "public",
      "watchers": null
    }
  ],
  "sort": "best_match",
  "source_url": "https://github.com/search?type=repositories&q=language%3Ago%20stars%3A%3E10000",
  "total_count": 462,
  "upstream_requests": 1
}
```

### Response fields

| Field | Meaning |
|---|---|
| `total_count` | Total number of matching repositories found by GitHub, capped at 1,000 accessible results. |
| `repositories[].full_name` | Full repository identifier including the owner and repository name formatted as owner/repo. |
| `repositories[].stars` | Total count of GitHub stars awarded to the repository. |
| `repositories[].forks` | Total number of direct forks created from the repository. |
| `repositories[].language` | Primary programming language detected in the repository codebase. |
| `repositories[].topics` | List of topic tags applied to the repository by its maintainers. |
| `repositories[].license.spdx_id` | Standard SPDX identifier for the repository's open-source license. |
| `repositories[].open_issues_and_prs` | Combined count of currently open issues and pull requests. |
| `repositories[].pushed_at` | Timestamp of the most recent git push to any branch, formatted as an ISO 8601 UTC date string. |
| `repositories[].owner.type` | Classification of the repository owner, typically User or Organization. |

### Notes

- Results are paginated up to a hard maximum of 1,000 accessible records, calculated as page multiplied by per_page.
- Queries accept GitHub search qualifiers like language:, stars:, org:, topic:, and created:.
- Unauthenticated requests are limited to 10 requests per minute per IP address.
- To search for GitHub user accounts instead of repositories, use [github/search-users](/apis/github/search-users).
- Data comes from GitHub and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/github/search-repos.json`](../../../catalog/models/github/search-repos.json) · Store page: https://www.sandbase.ai/model/github/search-repos
