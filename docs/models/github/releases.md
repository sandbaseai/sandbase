# GitHub Releases API: pricing, parameters and code examples

`github/releases` · data API · GitHub · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

One page of a repository's releases, newest first, including pre-releases and drafts visible to the public, each with tag, name, notes body, post date and assets.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "github/releases"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('github/releases', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("github/releases", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "github/releases", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/github/releases` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | HTTPS github.com/{owner}/{name} URL; deeper paths (issues, tree, ...) are accepted and reduced to the repository. Provide exactly one of repo or url. Pattern:…  |
| `page` | number |  | 1-based page; has_next in the response says whether page+1 exists.  |
| `repo` | string |  | Repository as `owner/name` (for example `firecrawl/firecrawl`), or the repository name when paired with `owner`. Provide `repo` (optionally with `owner`) or `url`. Pattern:…  |
| `owner` | string |  | Repository owner (user or organization), paired with `repo` as the repository name, for example `owner: "firecrawl"`, `repo: "firecrawl"`. Pattern: ^@?[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?$.  |
| `per_page` | number |  | Records per page.  |

## Details

Returns a paginated list of GitHub releases for a target repository in reverse-chronological order, including release tags, titles, release notes, publish dates, and downloadable assets. Requests require identifying the repository using either a full GitHub `url` or a repository string via `repo` (optionally combined with `owner`). Optional `page` and `per_page` parameters control pagination across results.

### Use cases

- Tracking version history, changelogs, and release cadence for dependencies.
- Downloading release assets or source code tarballs from specific tag versions.
- Auditing newly published pre-releases and draft releases across monitored repositories.
- Displaying external project release notes inside developer portals or internal dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/github/releases" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `owner` | string | No | Repository owner (user or organization), paired with `repo` as the repository name, for example `owner: "firecrawl"`, `repo: "firecrawl"`. Pattern: ^@?[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?$. |
| `page` | number | No | 1-based page; has_next in the response says whether page+1 exists. |
| `per_page` | number | No | Records per page. |
| `repo` | string | No | Repository as `owner/name` (for example `firecrawl/firecrawl`), or the repository name when paired with `owner`. Provide `repo` (optionally with `owner`) or `url`. Pattern: ^@?/?(?:[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?/)?[A-Za-z0-9._-]{1,100}(?:\.git)?/?$. |
| `url` | string | No | HTTPS github.com/{owner}/{name} URL; deeper paths (issues, tree, ...) are accepted and reduced to the repository. Provide exactly one of repo or url. Pattern: ^(?:https?://)?(?:www\.)?github\.com/[A-Za-z0-9-]{1,39}/[A-Za-z0-9._-]{1,100}(?:[/?#].*)?$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "09364eece28e2bf736e079a905fbf45a8d212e8c83075d5f1650ec2d897f8f85",
      "capability": "repositories/releases",
      "error": {
        "code": "missing_option",
        "message": "repositories/releases requires one of repo or url.",
        "status": 400
      },
      "feedbackRef": "ajrPvSWkW34",
      "feedbackToken": "v1.WyIwOTM2NGVlY2UyOGUyYmY3MzZlMDc5YTkwNWZiZjQ1YThkMjEyZThjODMwNzVkNWYxNjUwZWMyZDg5N2Y4Zjg1IiwiZ2l0aHViLWNvbSIsInJlcG9zaXRvcmllcy9yZWxlYXNlcyIsMTc5NzE4NDQwMl...",
      "provider": "github-com"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List containing execution responses and operational status records for the target repository. |
| `alexandria[].alexandriaId` | Unique 64-character hexadecimal identifier assigned to the API execution record. |
| `alexandria[].capability` | Name of the capability executed, such as repositories/releases. |
| `alexandria[].error.code` | Error code string returned if the request fails validation, such as missing_option. |
| `alexandria[].error.message` | Description explaining the error condition and missing required parameters. |
| `alexandria[].error.status` | HTTP status code representing the error state, such as 400. |
| `alexandria[].provider` | Integration service provider handling the request, typically github-com. |

### Notes

- You must supply either `url` (a standard GitHub repository link) or `repo` (as `owner/repo` or paired with `owner`); requests omitting both return an HTTP 400 error.
- Pagination is 1-based and controlled via `page` and `per_page`; check `has_next` in successful responses to determine if additional pages exist.
- To retrieve only the single most recent stable release instead of a paginated list, consider using [github/latest-release](/apis/github/latest-release).
- Data comes from GitHub and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/github/releases.json`](../../../catalog/models/github/releases.json) · Store page: https://www.sandbase.ai/model/github/releases
