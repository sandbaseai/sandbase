# GitHub Search Users API: pricing, parameters and code examples

`github/search-users` · data API · GitHub · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Search public GitHub users and organizations by free text (matched against login and name only) and qualifiers: location, primary language, follower count, repository count, account creation date and account type,…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "github/search-users"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('github/search-users', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("github/search-users", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "github/search-users", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/github/search-users` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | Page.  |
| `sort` | string |  | Sort.  |
| `type` | string |  | Only users or only organizations.  |
| `order` | string |  | Order.  |
| `query` | string |  | Free text and GitHub user-search qualifiers. Text is matched against login and name (in:login,name is added unless in:login or in:name is given); in:email and @ are refused.  |
| `repos` | string |  | Public repository count: N, >N, >=N, <N, <=N or N..M.  |
| `created` | string |  | Account creation date: YYYY-MM-DD, >=YYYY-MM-DD (or >, <, <=) or YYYY-MM-DD..YYYY-MM-DD.  |
| `language` | string |  | Primary language of the account's repositories, for example Rust.  |
| `location` | string |  | Profile location text, for example Berlin or San Francisco.  |
| `per_page` | number |  | Per page.  |
| `followers` | string |  | Follower count: N, >N, >=N, <N, <=N or N..M.  |

## Details

The GitHub Search Users API searches public GitHub users and organizations using text keywords and attribute qualifiers such as location, primary language, account creation date, or repository counts. Requests accept a combination of filtering parameters, pagination settings, and sort options. The response returns a paginated list of matching accounts containing basic identity metadata, profile links, and total match counts.

### Use cases

- Find software developers located in a specific metropolitan area for local technical recruitment.
- Identify organizations and developers who primarily publish repositories written in a specific language.
- Discover high-influence contributors by filtering for accounts with a minimum follower threshold.
- Track recently created GitHub accounts matching specific keyword identifiers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/github/search-users" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"location": "Portland, OR"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `created` | string | No | Account creation date: YYYY-MM-DD, >=YYYY-MM-DD (or >, <, <=) or YYYY-MM-DD..YYYY-MM-DD. |
| `followers` | string | No | Follower count: N, >N, >=N, <N, <=N or N..M. |
| `language` | string | No | Primary language of the account's repositories, for example Rust. |
| `location` | string | No | Profile location text, for example Berlin or San Francisco. |
| `order` | string | No | Order. |
| `page` | number | No | Page. |
| `per_page` | number | No | Per page. |
| `query` | string | No | Free text and GitHub user-search qualifiers. Text is matched against login and name (in:login,name is added unless in:login or in:name is given); in:email and @ are refused. |
| `repos` | string | No | Public repository count: N, >N, >=N, <N, <=N or N..M. |
| `sort` | string | No | Sort. |
| `type` | string | No | Only users or only organizations. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 10,
  "has_next": true,
  "incomplete_results": false,
  "next_page": 2,
  "observed_at_ms": 1797239294759,
  "order": "desc",
  "page": 1,
  "per_page": 10,
  "query": "location:\"Portland, OR\"",
  "sort": "best_match",
  "source_url": "https://github.com/search?type=users&q=location%3A%22Portland%2C%20OR%22",
  "total_count": 14780,
  "upstream_requests": 1,
  "users": [
    {
      "avatar_url": "https://avatars.githubusercontent.com/u/1024025?v=4",
      "html_url": "https://github.com/torvalds",
      "id": 1024025,
      "login": "torvalds",
      "score": 1,
      "type": "User"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of user records returned in the current response page. |
| `has_next` | Boolean flag indicating whether additional pages of search results are available. |
| `next_page` | The page number to pass in subsequent requests to retrieve the next set of results, or null if on the last page. |
| `total_count` | The total number of accounts matching the query across all of GitHub. |
| `users[].id` | The unique integer identifier assigned to the account by GitHub. |
| `users[].login` | The GitHub username or organization handle. |
| `users[].html_url` | The web URL to the account's public GitHub profile page. |
| `users[].avatar_url` | The image URL for the account's profile avatar. |
| `users[].type` | The account type classification, such as 'User' or 'Organization'. |
| `users[].score` | The internal relevance score assigned to the match by GitHub's search engine. |

### Notes

- Pagination is limited to the first 1,000 reachable results (page * per_page <= 1000).
- Queries containing '@' or 'in:email' are rejected to comply with GitHub's Acceptable Use Policy.
- Numeric and date fields like 'followers', 'repos', and 'created' support range qualifiers such as '>=N', '<N', or 'N..M'.
- To search for repositories associated with discovered users, use [github/search-repos](/apis/github/search-repos).
- Data comes from GitHub and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/github/search-users.json`](../../../catalog/models/github/search-users.json) · Store page: https://www.sandbase.ai/model/github/search-users
