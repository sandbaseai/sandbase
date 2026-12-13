# GitHub Search Users API: pricing, parameters and code examples

`github/search-users` · data API · GitHub · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Search public GitHub users and organizations by free text (matched against login and name only) and qualifiers: location, primary language, follower count, repository count, account creation date and account type,…

## Pricing

- **$0.01 per call** (USD)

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

This API searches public GitHub user and organization accounts using keywords and qualification filters. Requests require at least one search criterion such as query, location, language, followers, repos, created, or type. The endpoint returns matching account identifiers and profile links paginated by match rank, follower count, repository count, or join date.

### Use cases

- Find developers located in a specific city who primarily publish repositories in a designated programming language.
- Identify organizations that manage more than a target number of public repositories.
- Discover high-influence contributors by setting a minimum follower count threshold.
- Monitor newly registered accounts created within a specific calendar date range.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/github/search-users" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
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
  "alexandria": [
    {
      "alexandriaId": "68bda6353ddb1f7a2d06578fef48403761ba0fb200f2560d1c11a5257bbb0c36",
      "capability": "repositories/search_users",
      "error": {
        "code": "missing_option",
        "message": "repositories/search_users requires one of query or location or language or followers or repos or created or type.",
        "status": 400
      },
      "feedbackRef": "aZEgiRmmtfr",
      "feedbackToken": "v1.WyI2OGJkYTYzNTNkZGIxZjdhMmQwNjU3OGZlZjQ4NDAzNzYxYmEwZmIyMDBmMjU2MGQxYzExYTUyNTdiYmIwYzM2IiwiZ2l0aHViLWNvbSIsInJlcG9zaXRvcmllcy9zZWFyY2hfdXNlcnMiLDE3OTcxOD...",
      "provider": "github-com"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List of provider execution responses and query outcomes. |
| `alexandria[].alexandriaId` | Unique hex identifier assigned to the specific query execution. |
| `alexandria[].capability` | Name of the invoked operation capability, such as repositories/search_users. |
| `alexandria[].error.code` | Machine-readable error category string returned when parameters are invalid or missing. |
| `alexandria[].error.message` | Explanation of the failure, including any missing required query options. |
| `alexandria[].error.status` | HTTP status code representing the result state, such as 400 for bad input. |
| `alexandria[].feedbackRef` | Alphanumeric reference token for tracking and logging the execution. |
| `alexandria[].feedbackToken` | Encoded security token associated with this query transaction. |
| `alexandria[].provider` | Source provider identifier associated with the request, such as github-com. |

### Notes

- Requests must include at least one filter parameter among query, location, language, followers, repos, created, or type.
- Pagination is limited to a maximum depth where page multiplied by per_page does not exceed 1,000 results.
- Queries containing an '@' character or the 'in:email' qualifier are rejected.
- To search for repositories rather than account profiles, use [github/search-repos](/apis/github/search-repos).
- Data comes from GitHub and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/github/search-users.json`](../../../catalog/models/github/search-users.json) · Store page: https://www.sandbase.ai/model/github/search-users
