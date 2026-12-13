# GitHub Repo Advisories API: pricing, parameters and code examples

`github/repo-advisories` · data API · GitHub · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Published security advisories of one GitHub repository (its Security > Advisories tab) by owner/name or URL, or one of them by GHSA id or github.com/{owner}/{name}/security/advisories/GHSA-...

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "github/repo-advisories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('github/repo-advisories', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("github/repo-advisories", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "github/repo-advisories", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/github/repo-advisories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | github.com repository URL, its /security/advisories page, or one advisory's URL (which selects that advisory). Pattern: ^(?:https?://)?(?:www\.)?github\.com/[A-Za-z0-9-]{1,39}/[A-Za-z0-9._-]{1,100}(?:[/?#].*)?$.  |
| `repo` | string |  | Repository as `owner/name` (for example `firecrawl/firecrawl`), or the repository name when paired with `owner`. Provide `repo` (optionally with `owner`) or `url`. Pattern:…  |
| `sort` | string |  | Sort.  |
| `owner` | string |  | Repository owner (user or organization), paired with `repo` as the repository name, for example `owner: "firecrawl"`, `repo: "firecrawl"`. Pattern: ^@?[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?$.  |
| `cursor` | string |  | next_cursor from the previous page. Pattern: ^[A-Za-z0-9+/=%_-]+$.  |
| `ghsa_id` | string |  | GHSA id, for example GHSA-jfh8-c2jp-5v3q. Pattern: ^[Gg][Hh][Ss][Aa](?:-[23456789cfghjmpqrvwxCFGHJMPQRVWX]{4}){3}$.  |
| `per_page` | number |  | Per page.  |
| `direction` | string |  | Direction.  |

## Details

Returns security advisories published by maintainers for a specific GitHub repository, including summaries, CVSS scores, CWEs, vulnerable versions, and patch details. Requests require either a repository identifier via `repo` (optionally split with `owner`) or a direct repository `url`. A specific advisory can also be queried directly by providing a `ghsa_id` or an advisory URL.

### Use cases

- Audit a repository for repository-level maintainer security advisories that are not listed in global databases.
- Retrieve CVSS severity scores and affected package ranges for a specific GHSA identifier.
- Track newly published security patches and remediation versions across critical dependencies.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/github/repo-advisories" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cursor` | string | No | next_cursor from the previous page. Pattern: ^[A-Za-z0-9+/=%_-]+$. |
| `direction` | string | No | Direction. |
| `ghsa_id` | string | No | GHSA id, for example GHSA-jfh8-c2jp-5v3q. Pattern: ^[Gg][Hh][Ss][Aa](?:-[23456789cfghjmpqrvwxCFGHJMPQRVWX]{4}){3}$. |
| `owner` | string | No | Repository owner (user or organization), paired with `repo` as the repository name, for example `owner: "firecrawl"`, `repo: "firecrawl"`. Pattern: ^@?[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?$. |
| `per_page` | number | No | Per page. |
| `repo` | string | No | Repository as `owner/name` (for example `firecrawl/firecrawl`), or the repository name when paired with `owner`. Provide `repo` (optionally with `owner`) or `url`. Pattern: ^@?/?(?:[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?/)?[A-Za-z0-9._-]{1,100}(?:\.git)?/?$. |
| `sort` | string | No | Sort. |
| `url` | string | No | github.com repository URL, its /security/advisories page, or one advisory's URL (which selects that advisory). Pattern: ^(?:https?://)?(?:www\.)?github\.com/[A-Za-z0-9-]{1,39}/[A-Za-z0-9._-]{1,100}(?:[/?#].*)?$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "91c14dbbcdd18ec9774469e47d8fc187324cb5007cf815c7aae48358c4b79233",
      "capability": "repositories/repo_advisories",
      "error": {
        "code": "missing_option",
        "message": "repositories/repo_advisories requires one of repo or url.",
        "status": 400
      },
      "feedbackRef": "ae-aqTGFJGP",
      "feedbackToken": "v1.WyI5MWMxNGRiYmNkZDE4ZWM5Nzc0NDY5ZTQ3ZDhmYzE4NzMyNGNiNTAwN2NmODE1YzdhYWU0ODM1OGM0Yjc5MjMzIiwiZ2l0aHViLWNvbSIsInJlcG9zaXRvcmllcy9yZXBvX2Fkdmlzb3JpZXMiLDE3OT...",
      "provider": "github-com"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List containing the capability execution results or error details for the repository advisory query. |
| `alexandria[].alexandriaId` | A 64-character hexadecimal unique identifier assigned to this query execution. |
| `alexandria[].capability` | The specific capability invoked, which is `repositories/repo_advisories`. |
| `alexandria[].error` | Error container present when a request fails validation or processing. |
| `alexandria[].error.code` | Machine-readable error identifier string, such as `missing_option`. |
| `alexandria[].error.message` | Human-readable description explaining why the request failed. |
| `alexandria[].error.status` | HTTP status code associated with the error, such as 400 for bad requests. |
| `alexandria[].feedbackRef` | Short feedback reference string used to track the query result. |
| `alexandria[].feedbackToken` | Opaque token string passed back to submit feedback on the specific result. |
| `alexandria[].provider` | Identifier of the data source provider, which is `github-com`. |

### Notes

- You must supply either `repo` (formatted as `owner/name` or paired with `owner`) or `url` pointing to the repository or specific advisory.
- Pagination is handled using `cursor` tokens returned from previous pages, ordered newest first by default via `sort` and `direction`.
- Unknown repositories or advisories return a `not_found` error status.
- To search across all public advisories rather than a single repository, use [github/search-advisories](/apis/github/search-advisories) or inspect individual advisories via [github/advisory](/apis/github/advisory).
- Data comes from GitHub and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/github/repo-advisories.json`](../../../catalog/models/github/repo-advisories.json) · Store page: https://www.sandbase.ai/model/github/repo-advisories
