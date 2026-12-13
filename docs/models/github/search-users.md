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

Search public GitHub users and organizations by free text (matched against login and name only) and qualifiers: location, primary language, follower count, repository count, account creation date and account type, sorted by best match, followers, repositories or join date. Returns one page of logins with profile URLs; call user for a profile. total_count is GitHub's overall match count, capped at 1000 reachable results (page * per_page <= 1000). Searching by email address (an @ in the query or in:email) is refused, following GitHub's Acceptable Use Policy. Keyless search is limited to 10 requests per minute per IP; a qualifier value GitHub rejects fails with invalid_input and GitHub's message.

### When to use

Search public GitHub users and organizations by free text (matched against login and name only) and qualifiers: location, primary language, follower count, repository count, account creation date and account type, sorted by best match, followers, repositories or join date. Returns one page of logins with profile URLs; call user for a profile. total_count is GitHub's overall match count, capped at 1000 reachable results (page * per_page <= 1000). Searching by email address (an @ in the query or in:email) is refused, following GitHub's Acceptable Use Policy. Keyless search is limited to 10 requests per minute per IP; a qualifier value GitHub rejects fails with invalid_input and GitHub's message.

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
      "alexandriaId": "56ee91c3585c29f16e2fd596edeb79f1ee37baa009c86484a43a218863b0503d",
      "capability": "repositories/search_users",
      "error": {
        "code": "missing_option",
        "message": "repositories/search_users requires one of query or location or language or followers or repos or created or type.",
        "status": 400
      },
      "feedbackRef": "apm6EB6o4P5",
      "feedbackToken": "v1.WyI1NmVlOTFjMzU4NWMyOWYxNmUyZmQ1OTZlZGViNzlmMWVlMzdiYWEwMDljODY0ODRhNDNhMjE4ODYzYjA1MDNkIiwiZ2l0aHViLWNvbSIsInJlcG9zaXRvcmllcy9zZWFyY2hfdXNlcnMiLDE3OTcxMj...",
      "provider": "github-com"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from GitHub through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/github/search-users.json`](../../../catalog/models/github/search-users.json) · Store page: https://www.sandbase.ai/model/github/search-users
