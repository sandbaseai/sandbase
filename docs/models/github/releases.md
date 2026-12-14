# GitHub Releases API: pricing, parameters and code examples

`github/releases` · data API · GitHub · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

One page of a repository's releases, newest first, including pre-releases and drafts visible to the public, each with tag, name, notes body, post date and assets.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

Returns a paginated list of public releases for a GitHub repository in reverse chronological order, including drafts and pre-releases. Each entry contains metadata such as tag names, release notes, timestamps, author details, and binary download URLs. Requests require either a repository identifier via `repo` (optionally split with `owner`) or a complete GitHub repository `url`.

### Use cases

- Tracking software update logs and release notes across third-party dependencies.
- Auditing changelogs for breaking changes or newly introduced features over time.
- Retrieving source code archive links and downloadable assets for specific release tags.
- Checking whether recent releases are flagged as pre-release versions or stable builds.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/github/releases" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"repo": "firecrawl/firecrawl"}'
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
  "count": 30,
  "has_next": true,
  "next_page": 2,
  "observed_at_ms": 1797262173633,
  "page": 1,
  "per_page": 30,
  "releases": [
    {
      "assets": [],
      "assets_count": 0,
      "author": {
        "avatar_url": "https://avatars.githubusercontent.com/u/257320934?v=4",
        "html_url": "https://github.com/rhys-firecrawl",
        "id": 257320934,
        "login": "rhys-firecrawl",
        "type": "User"
      },
      "body": "# Firecrawl v2.11.0\r\n \r\n## Improvements\r\n \r\n- **Firecrawl Research Index** — Added a specialized index for agentic AI/ML research: search across 3M+ arXiv pa...",
      "created_at": "2026-06-18T17:30:07Z",
      "draft": false,
      "id": 342004247,
      "name": "Firecrawl v2.11.0",
      "prerelease": false,
      "published_at": "2026-06-19T15:09:30Z",
      "source_url": "https://github.com/firecrawl/firecrawl/releases/tag/v2.11.0",
      "tag_name": "v2.11.0",
      "tarball_url": "https://api.github.com/repos/firecrawl/firecrawl/tarball/v2.11.0",
      "target_commitish": "main",
      "zipball_url": "https://api.github.com/repos/firecrawl/firecrawl/zipball/v2.11.0"
    }
  ],
  "repo": "firecrawl/firecrawl",
  "source_url": "https://github.com/firecrawl/firecrawl/releases?page=1",
  "upstream_requests": 1
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of release records returned in the current response page. |
| `has_next` | Boolean indicator showing whether another page of releases is available. |
| `next_page` | The page number to pass in the next request to fetch the subsequent set of releases. |
| `releases[].id` | The unique numerical identifier for the release. |
| `releases[].tag_name` | The Git tag name associated with the release. |
| `releases[].body` | The markdown or text contents of the release notes. |
| `releases[].published_at` | The ISO 8601 UTC timestamp when the release was published. |
| `releases[].prerelease` | Boolean indicating whether the release is marked as a pre-release version. |
| `releases[].author.login` | The GitHub username of the account that created the release. |
| `releases[].tarball_url` | The URL to download the repository source code tar archive for this release. |

### Notes

- Specify the target repository using either a combined `repo` path like `owner/name`, individual `owner` and `repo` fields, or a full GitHub `url`.
- Pagination is 1-based and controlled using `page` and `per_page`; check `has_next` or `next_page` to continue fetching subsequent records.
- If you only need the single most recent stable release rather than historical pages, use [github/latest-release](/apis/github/latest-release).
- Data comes from GitHub and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/github/releases.json`](../../../catalog/models/github/releases.json) · Store page: https://www.sandbase.ai/model/github/releases
